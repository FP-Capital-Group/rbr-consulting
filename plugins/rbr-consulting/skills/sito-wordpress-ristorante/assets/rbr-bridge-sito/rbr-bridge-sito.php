<?php
/**
 * Plugin Name:       RBR – Bridge sito
 * Description:       Endpoint REST per pubblicare una pagina HTML intera senza che WordPress ne alteri il codice, caricare foto, impostare SEO/hreflang/JSON-LD e svuotare le cache dell'hosting. Solo per amministratori. Versione ridotta e irrobustita dell'RBR WordPress Bridge 1.4.0 di Leo Franco.
 * Version:           1.5.0
 * Requires at least: 6.5
 * Requires PHP:      7.4
 * Author:            Restaurant Business Revolution
 * License:           GPL-2.0-or-later
 *
 * Namespace REST: rbr-bridge/v1 (come il bridge 1.4.0: i due plugin NON vanno tenuti attivi insieme).
 * Rotte: GET /status · GET|POST /raw/{id} · POST /media · GET|POST /seo/{id} · POST /cache/purge
 * Nessuna rotta pubblica e nessun modulo: i contatti passano da rbr-moduli → GHL del cliente.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

const RBRB_NS    = 'rbr-bridge/v1';
const RBRB_TOKEN = 'rbrb_token';
// Chiavi con «_» davanti: protette, un autore non può scriverle dai Campi personalizzati.
const RBRB_RAW     = '_rbrb_raw_html';
const RBRB_SEO     = '_rbrb_seo';
const RBRB_GIORNI  = 30; // durata del token

// ─── Accesso ─────────────────────────────────────────────────────────────────────────────────────────

/** Solo amministratori che possono pubblicare HTML non filtrato. */
function rbrb_permesso() {
	return current_user_can( 'manage_options' ) && current_user_can( 'unfiltered_html' );
}

/**
 * Token nell'header X-RBR-Token, per gli hosting (nginx/Plesk) che tolgono l'header Authorization e rendono
 * inutilizzabile la password per le applicazioni. Salvato solo come hash, scade dopo RBRB_GIORNI.
 */
function rbrb_token_utente( $user_id ) {
	if ( $user_id || empty( $_SERVER['HTTP_X_RBR_TOKEN'] ) ) {
		return $user_id;
	}
	$percorso = (string) wp_parse_url( (string) ( $_SERVER['REQUEST_URI'] ?? '' ), PHP_URL_PATH );
	if ( empty( $_GET['rest_route'] ) && false === strpos( $percorso, '/' . rest_get_url_prefix() . '/' ) ) {
		return $user_id;
	}
	$s = get_option( RBRB_TOKEN );
	if ( empty( $s['hash'] ) || empty( $s['utente'] ) || empty( $s['scade'] ) || time() > (int) $s['scade'] ) {
		return $user_id;
	}
	$dato = hash( 'sha256', trim( (string) wp_unslash( $_SERVER['HTTP_X_RBR_TOKEN'] ) ) );
	if ( ! hash_equals( $s['hash'], $dato ) ) {
		return $user_id;
	}
	// niente user_can(): altri plugin agganciati lì richiamano wp_get_current_user() e si entra in un giro infinito
	$u = get_userdata( (int) $s['utente'] );
	return $u && ! empty( $u->allcaps['manage_options'] ) ? (int) $u->ID : $user_id;
}

function rbrb_pagina_token() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$nuovo = '';
	if ( isset( $_POST['rbrb_azione'] ) && check_admin_referer( 'rbrb_token' ) ) {
		if ( 'genera' === $_POST['rbrb_azione'] ) {
			$nuovo = wp_generate_password( 48, false, false );
			update_option( RBRB_TOKEN, array(
				'hash'   => hash( 'sha256', $nuovo ),
				'utente' => get_current_user_id(),
				'scade'  => time() + RBRB_GIORNI * DAY_IN_SECONDS,
			), false );
		} else {
			delete_option( RBRB_TOKEN );
		}
	}
	$s      = get_option( RBRB_TOKEN );
	$attivo = ! empty( $s['scade'] ) && time() < (int) $s['scade'];
	echo '<div class="wrap"><h1>RBR Bridge</h1>';
	echo '<p>Serve solo se la password per le applicazioni non funziona su questo hosting. A lavoro finito revocalo.</p>';
	if ( $nuovo ) {
		echo '<div class="notice notice-success"><p><strong>Copialo ora, non verrà più mostrato:</strong></p><p><input type="text" readonly class="large-text code" value="' . esc_attr( $nuovo ) . '" onclick="this.select()"></p></div>';
	}
	echo '<p>Stato: ' . ( $attivo ? 'token attivo fino al ' . esc_html( wp_date( 'd/m/Y', (int) $s['scade'] ) ) : 'nessun token attivo' ) . '</p><form method="post">';
	wp_nonce_field( 'rbrb_token' );
	echo '<button class="button button-primary" name="rbrb_azione" value="genera">Genera token</button> ';
	echo '<button class="button" name="rbrb_azione" value="revoca">Revoca token</button></form></div>';
}

// ─── Stato e cache ───────────────────────────────────────────────────────────────────────────────────

function rbrb_stato() {
	return array(
		'site_url'         => get_site_url(),
		'home_url'         => home_url( '/' ),
		'wp_version'       => get_bloginfo( 'version' ),
		'bridge_version'   => '1.5.0',
		'tema'             => get_stylesheet(),
		'block_theme'      => wp_is_block_theme(),
		'elementor_active' => defined( 'ELEMENTOR_VERSION' ),
		'rbr_moduli'       => shortcode_exists( 'rbr_modulo' ),
		'show_on_front'    => get_option( 'show_on_front' ),
		'front_page_id'    => (int) get_option( 'page_on_front' ),
		'permalink'        => get_option( 'permalink_structure' ),
		'visibile_ai_motori' => '1' === (string) get_option( 'blog_public' ),
	);
}

function rbrb_svuota_cache() {
	$fatto = array();
	$prova = function ( $nome, $fn ) use ( &$fatto ) {
		try {
			$fn();
			$fatto[] = $nome;
		} catch ( \Throwable $e ) {
			$fatto[] = $nome . ':errore';
		}
	};
	$aruba = 'ArubaSPA\HiSpeedCache\Purger\WpPurger';
	if ( defined( 'AHSC_PURGER' ) && class_exists( $aruba ) ) {
		$prova( 'aruba-hispeed', function () use ( $aruba ) {
			$c = new $aruba();
			$c->setPurger( AHSC_PURGER );
			$c->purgeAll();
		} );
	}
	if ( function_exists( 'wpfc_clear_all_cache' ) ) {
		$prova( 'wp-fastest-cache', function () { wpfc_clear_all_cache( true ); } );
	}
	if ( defined( 'LSCWP_V' ) ) {
		$prova( 'litespeed', function () { do_action( 'litespeed_purge_all' ); } );
	}
	foreach ( array( 'wp-rocket' => 'rocket_clean_domain', 'w3-total-cache' => 'w3tc_flush_all', 'wp-super-cache' => 'wp_cache_clear_cache', 'siteground' => 'sg_cachepress_purge_cache' ) as $nome => $fn ) {
		if ( function_exists( $fn ) ) {
			$prova( $nome, $fn );
		}
	}
	wp_cache_flush();
	return $fatto;
}

// ─── Pagina intera ───────────────────────────────────────────────────────────────────────────────────

function rbrb_pagina_o_errore( $id ) {
	$p = get_post( (int) $id );
	return $p && in_array( $p->post_type, array( 'page', 'post' ), true ) ? $p : new WP_Error( 'rbr_not_found', 'Pagina non trovata.', array( 'status' => 404 ) );
}

function rbrb_raw_leggi( $r ) {
	$p = rbrb_pagina_o_errore( $r['id'] );
	if ( is_wp_error( $p ) ) {
		return $p;
	}
	$h = (string) get_post_meta( $p->ID, RBRB_RAW, true );
	return array( 'id' => $p->ID, 'enabled' => '' !== $h, 'length' => strlen( $h ), 'html' => $h );
}

function rbrb_raw_scrivi( $r ) {
	$p = rbrb_pagina_o_errore( $r['id'] );
	if ( is_wp_error( $p ) ) {
		return $p;
	}
	$h = $r->get_param( 'html' );
	if ( ! is_string( $h ) ) {
		return new WP_Error( 'rbr_missing_html', 'Manca html (stringa vuota = torna al contenuto normale).', array( 'status' => 400 ) );
	}
	if ( '' === $h ) {
		delete_post_meta( $p->ID, RBRB_RAW );
	} else {
		update_post_meta( $p->ID, RBRB_RAW, wp_slash( $h ) ); // wp_slash: sennò spariscono i backslash delle regex
	}
	return array( 'id' => $p->ID, 'enabled' => '' !== $h, 'length' => strlen( $h ), 'purged' => rbrb_svuota_cache() );
}

/** Pagina grezza della richiesta corrente, oppure ''. Rispetta password e bozze. */
function rbrb_raw_corrente() {
	if ( is_admin() || is_feed() || ! is_singular() || post_password_required( get_queried_object_id() ) ) {
		return '';
	}
	return (string) get_post_meta( get_queried_object_id(), RBRB_RAW, true );
}

/**
 * Nel contenuto si mette solo un segnaposto: il codice vero entra all'ultimo, sull'output finito. Così il tema a
 * blocchi (wptexturize sull'intero template) non trasforma più «&&» in «&#038;&#038;».
 * Lo shortcode [rbr_modulo …] viene eseguito: è il modulo che scrive nel GHL del cliente.
 */
function rbrb_segnaposto( $contenuto ) {
	if ( (int) get_the_ID() !== (int) get_queried_object_id() ) {
		return $contenuto;
	}
	$h = rbrb_raw_corrente();
	if ( '' === $h ) {
		return $contenuto;
	}
	$GLOBALS['rbrb_pronto'] = preg_replace_callback( '/\[rbr_modulo\b[^\]]*\]/', function ( $m ) {
		return do_shortcode( $m[0] );
	}, $h );
	return '<!--rbrb-pagina-->';
}

function rbrb_avvia_buffer() {
	if ( '' !== rbrb_raw_corrente() ) {
		ob_start( function ( $out ) {
			return isset( $GLOBALS['rbrb_pronto'] ) ? str_replace( '<!--rbrb-pagina-->', $GLOBALS['rbrb_pronto'], $out ) : $out;
		} );
	}
}

// ─── Foto ────────────────────────────────────────────────────────────────────────────────────────────

function rbrb_media( $r ) {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';
	$nome = sanitize_file_name( (string) $r->get_param( 'filename' ) );
	$dati = base64_decode( (string) $r->get_param( 'file_base64' ), true );
	// solo immagini raster: niente SVG (può contenere script) e niente PDF (il menu sta scritto in pagina)
	$tipo = wp_check_filetype( $nome, array( 'jpg|jpeg' => 'image/jpeg', 'png' => 'image/png', 'webp' => 'image/webp' ) );
	if ( ! $dati || ! $tipo['type'] ) {
		return new WP_Error( 'rbr_bad_file', 'Servono filename (.jpg .png .webp) e file_base64 valido.', array( 'status' => 400 ) );
	}
	$info = @getimagesizefromstring( $dati );
	if ( ! $info || $info['mime'] !== $tipo['type'] ) {
		return new WP_Error( 'rbr_bad_file', 'Il contenuto non corrisponde al tipo di immagine.', array( 'status' => 400 ) );
	}
	$su = wp_upload_bits( $nome, null, $dati );
	if ( $su['error'] ) {
		return new WP_Error( 'rbr_upload', $su['error'], array( 'status' => 500 ) );
	}
	$alt = sanitize_text_field( (string) $r->get_param( 'alt' ) );
	$id  = wp_insert_attachment( array( 'post_mime_type' => $tipo['type'], 'post_title' => $alt ? $alt : pathinfo( $nome, PATHINFO_FILENAME ), 'post_status' => 'inherit' ), $su['file'], 0, true );
	if ( is_wp_error( $id ) ) {
		return $id;
	}
	wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $su['file'] ) );
	update_post_meta( $id, '_wp_attachment_image_alt', $alt );
	return array( 'id' => $id, 'url' => wp_get_attachment_url( $id ), 'alt' => $alt );
}

// ─── SEO (da usare SOLO se non c'è già un plugin SEO: sennò i tag escono doppi) ──────────────────────

function rbrb_seo_dati( $id ) {
	$s = get_post_meta( (int) $id, RBRB_SEO, true );
	return is_array( $s ) ? $s : array();
}

function rbrb_seo_leggi( $r ) {
	$p = rbrb_pagina_o_errore( $r['id'] );
	return is_wp_error( $p ) ? $p : array( 'id' => $p->ID ) + rbrb_seo_dati( $p->ID );
}

function rbrb_seo_scrivi( $r ) {
	$p = rbrb_pagina_o_errore( $r['id'] );
	if ( is_wp_error( $p ) ) {
		return $p;
	}
	$s = rbrb_seo_dati( $p->ID ); // si aggiornano solo i campi mandati
	foreach ( array( 'title', 'description', 'og_title', 'og_description', 'lang', 'og_locale' ) as $k ) {
		if ( null !== $r->get_param( $k ) ) {
			$s[ $k ] = sanitize_text_field( (string) $r->get_param( $k ) );
		}
	}
	if ( null !== $r->get_param( 'og_image' ) ) {
		$s['og_image'] = esc_url_raw( (string) $r->get_param( 'og_image' ) );
	}
	if ( null !== $r->get_param( 'noindex' ) ) {
		$s['noindex'] = rest_sanitize_boolean( $r->get_param( 'noindex' ) );
	}
	if ( is_array( $r->get_param( 'hreflang' ) ) ) {
		$s['hreflang'] = array();
		foreach ( $r->get_param( 'hreflang' ) as $codice => $url ) {
			$codice = preg_replace( '/[^A-Za-z-]/', '', (string) $codice );
			if ( $codice && $url ) {
				$s['hreflang'][ $codice ] = esc_url_raw( (string) $url );
			}
		}
	}
	if ( null !== $r->get_param( 'jsonld' ) ) {
		if ( ! is_array( $r->get_param( 'jsonld' ) ) ) {
			return new WP_Error( 'rbr_bad_jsonld', 'jsonld deve essere un oggetto JSON (oggetto vuoto = toglie).', array( 'status' => 400 ) );
		}
		$s['jsonld'] = $r->get_param( 'jsonld' );
	}
	update_post_meta( $p->ID, RBRB_SEO, wp_slash( $s ) );
	rbrb_svuota_cache();
	return rbrb_seo_leggi( $r );
}

function rbrb_seo_corrente() {
	return is_singular() ? rbrb_seo_dati( get_queried_object_id() ) : array();
}

function rbrb_seo_head() {
	$s = rbrb_seo_corrente();
	if ( ! $s ) {
		return;
	}
	$meta = function ( $attr, $nome, $v ) {
		if ( $v ) {
			echo '<meta ' . $attr . '="' . esc_attr( $nome ) . '" content="' . esc_attr( $v ) . '">' . "\n"; // phpcs:ignore
		}
	};
	$desc = $s['description'] ?? '';
	$meta( 'name', 'description', $desc );
	$meta( 'property', 'og:title', ( $s['og_title'] ?? '' ) ?: ( $s['title'] ?? '' ) );
	$meta( 'property', 'og:description', ( $s['og_description'] ?? '' ) ?: $desc );
	$meta( 'property', 'og:image', $s['og_image'] ?? '' );
	$meta( 'property', 'og:locale', $s['og_locale'] ?? '' );
	foreach ( $s['hreflang'] ?? array() as $codice => $url ) {
		echo '<link rel="alternate" hreflang="' . esc_attr( $codice ) . '" href="' . esc_url( $url ) . '">' . "\n";
	}
	if ( ! empty( $s['jsonld'] ) ) {
		echo '<script type="application/ld+json">' . wp_json_encode( $s['jsonld'], JSON_HEX_TAG ) . '</script>' . "\n";
	}
}

// ─── Aggancio ────────────────────────────────────────────────────────────────────────────────────────

add_action( 'plugins_loaded', function () {
	if ( defined( 'RBR_BRIDGE_NS' ) ) { // c'è ancora il bridge 1.4.0: questo resta fermo
		add_action( 'admin_notices', function () {
			echo '<div class="notice notice-error"><p>RBR Bridge sito è fermo: disattiva prima il vecchio «RBR WordPress Bridge» (le pagine grezze vanno ripubblicate).</p></div>';
		} );
		return;
	}
	add_filter( 'determine_current_user', 'rbrb_token_utente', 30 );
	add_action( 'admin_menu', function () {
		add_management_page( 'RBR Bridge', 'RBR Bridge', 'manage_options', 'rbr-bridge-sito', 'rbrb_pagina_token' );
	} );
	add_filter( 'the_content', 'rbrb_segnaposto', PHP_INT_MAX );
	add_action( 'template_redirect', 'rbrb_avvia_buffer', PHP_INT_MAX );
	add_action( 'wp_head', 'rbrb_seo_head' );
	add_filter( 'pre_get_document_title', function ( $t ) {
		$s = rbrb_seo_corrente();
		return ! empty( $s['title'] ) ? esc_html( $s['title'] ) : $t;
	}, 20 );
	add_filter( 'language_attributes', function ( $a ) {
		$s = rbrb_seo_corrente();
		return ! empty( $s['lang'] ) ? 'lang="' . esc_attr( $s['lang'] ) . '"' : $a;
	}, 20 );
	add_filter( 'wp_robots', function ( $robots ) {
		$s = rbrb_seo_corrente();
		return empty( $s['noindex'] ) ? $robots : wp_robots_no_robots( $robots );
	}, 20 );
	// pagina con lang «en…»: anche i moduli rbr-moduli escono in inglese
	add_action( 'wp', function () {
		$s = rbrb_seo_corrente();
		if ( 0 === strpos( $s['lang'] ?? '', 'en' ) ) {
			add_filter( 'determine_locale', function () { return 'en_US'; } );
		}
	} );
	// le cache dell'hosting (caso Aruba) non si svuotano da sole quando si scrive via REST
	add_action( 'rest_after_insert_page', 'rbrb_svuota_cache', 99, 0 );
	add_action( 'rest_after_insert_post', 'rbrb_svuota_cache', 99, 0 );

	add_action( 'rest_api_init', function () {
		$rotta = function ( $path, $metodi, $fn ) {
			register_rest_route( RBRB_NS, $path, array( 'methods' => $metodi, 'callback' => $fn, 'permission_callback' => 'rbrb_permesso' ) );
		};
		$rotta( '/status', 'GET', 'rbrb_stato' );
		$rotta( '/raw/(?P<id>\d+)', 'GET', 'rbrb_raw_leggi' );
		$rotta( '/raw/(?P<id>\d+)', 'POST', 'rbrb_raw_scrivi' );
		$rotta( '/media', 'POST', 'rbrb_media' );
		$rotta( '/seo/(?P<id>\d+)', 'GET', 'rbrb_seo_leggi' );
		$rotta( '/seo/(?P<id>\d+)', 'POST', 'rbrb_seo_scrivi' );
		$rotta( '/cache/purge', 'POST', function () {
			return array( 'purged' => rbrb_svuota_cache() );
		} );
	} );
} );

<?php
/**
 * Plugin Name:       CPAU Website
 * Description:       Installs and switches on the complete CPAU website (theme, all 17 pages, menu and forms) in one step, and lists the full address of every page under Tools › CPAU Site.
 * Version:           1.8.1
 * Requires at least: 6.0
 * Requires PHP:      7.4
 * Author:            Clinical Psychologists Association Uganda (CPAU)
 * License:           GPL-2.0-or-later
 * Text Domain:       cpau-site
 *
 * @package CPAU_Site
 */

defined( 'ABSPATH' ) || exit;

define( 'CPAU_SITE_THEME', 'cpau' );

/**
 * Copy the bundled theme into wp-content/themes/cpau, replacing any older copy.
 *
 * @return true|WP_Error
 */
function cpau_site_install_theme() {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	if ( ! WP_Filesystem() ) {
		return new WP_Error( 'cpau_fs', __( 'WordPress could not write to the themes folder. Upload "CPAU WordPress Theme.zip" in Appearance › Themes instead.', 'cpau-site' ) );
	}
	global $wp_filesystem;
	$from = plugin_dir_path( __FILE__ ) . 'theme/' . CPAU_SITE_THEME;
	$to   = trailingslashit( get_theme_root() ) . CPAU_SITE_THEME;
	if ( ! $wp_filesystem->is_dir( $to ) && ! $wp_filesystem->mkdir( $to, FS_CHMOD_DIR ) ) {
		return new WP_Error( 'cpau_mkdir', __( 'Could not create the CPAU theme folder.', 'cpau-site' ) );
	}
	$result = copy_dir( $from, $to );
	if ( is_wp_error( $result ) ) {
		return $result;
	}
	wp_clean_themes_cache();
	return true;
}

/**
 * On activation: install the theme, switch it on (which builds the pages and menu), and record the result.
 */
function cpau_site_activate() {
	$result = cpau_site_install_theme();
	if ( is_wp_error( $result ) ) {
		update_option( 'cpau_site_notice', $result->get_error_message() );
		return;
	}
	if ( get_stylesheet() !== CPAU_SITE_THEME ) {
		switch_theme( CPAU_SITE_THEME );
	} else {
		do_action( 'after_switch_theme', CPAU_SITE_THEME, wp_get_theme( CPAU_SITE_THEME ) );
	}
	update_option( 'cpau_site_notice', 'ok' );
}
register_activation_hook( __FILE__, 'cpau_site_activate' );

/**
 * When the plugin is updated to a newer version, refresh the theme files too.
 */
function cpau_site_maybe_update() {
	$plugin = get_file_data( __FILE__, array( 'Version' => 'Version' ) );
	if ( get_option( 'cpau_site_version' ) !== $plugin['Version'] && current_user_can( 'switch_themes' ) ) {
		if ( true === cpau_site_install_theme() ) {
			update_option( 'cpau_site_version', $plugin['Version'] );
		}
	}
}
add_action( 'admin_init', 'cpau_site_maybe_update' );

/**
 * One-time notice after activation.
 */
function cpau_site_admin_notice() {
	$note = get_option( 'cpau_site_notice' );
	if ( ! $note ) {
		return;
	}
	delete_option( 'cpau_site_notice' );
	if ( 'ok' === $note ) {
		printf(
			'<div class="notice notice-success is-dismissible"><p>%s <a href="%s">%s</a></p></div>',
			esc_html__( 'The CPAU website is installed and switched on.', 'cpau-site' ),
			esc_url( admin_url( 'tools.php?page=cpau-site' ) ),
			esc_html__( 'See the address of every page', 'cpau-site' )
		);
	} else {
		printf( '<div class="notice notice-error"><p>%s</p></div>', esc_html( $note ) );
	}
}
add_action( 'admin_notices', 'cpau_site_admin_notice' );

/**
 * Tools › CPAU Site: the full address of every page, and the setup steps left to do.
 */
function cpau_site_menu() {
	add_management_page( __( 'CPAU Site', 'cpau-site' ), __( 'CPAU Site', 'cpau-site' ), 'edit_pages', 'cpau-site', 'cpau_site_page' );
}
add_action( 'admin_menu', 'cpau_site_menu' );

function cpau_site_page() {
	$order = array( 'home', 'about', 'what-we-do', 'membership', 'cpd-supervision', 'register', 'mycpau', 'advocacy', 'news-events', 'committees', 'resources', 'get-help', 'find-a-psychologist', 'contact', 'gallery', 'merch', 'privacy' );
	echo '<div class="wrap"><h1>' . esc_html__( 'CPAU Website: Every Page', 'cpau-site' ) . '</h1>';
	echo '<p>' . esc_html__( 'Full web address of each page on this site. Copy any address to share it.', 'cpau-site' ) . '</p>';
	echo '<table class="widefat striped" style="max-width:900px"><thead><tr><th>' . esc_html__( 'Page', 'cpau-site' ) . '</th><th>' . esc_html__( 'Full Address', 'cpau-site' ) . '</th></tr></thead><tbody>';
	foreach ( $order as $slug ) {
		$page = get_page_by_path( $slug );
		if ( 'home' === $slug ) {
			$url   = home_url( '/' );
			$title = __( 'Home', 'cpau-site' );
		} elseif ( $page ) {
			$url   = get_permalink( $page );
			$title = get_the_title( $page );
		} else {
			continue;
		}
		printf( '<tr><td>%1$s</td><td><a href="%2$s" target="_blank" rel="noopener">%2$s</a></td></tr>', esc_html( $title ), esc_url( $url ) );
	}
	echo '</tbody></table>';
	echo '<h2>' . esc_html__( 'Before You Launch', 'cpau-site' ) . '</h2><ol>';
	echo '<li>' . esc_html__( 'Settings › Permalinks: choose "Post name" and save, so the addresses above work.', 'cpau-site' ) . '</li>';
	echo '<li>' . esc_html__( 'Appearance › Customize › CPAU Settings: enter the email that receives the forms, set the key notice bar, and untick the draft notice.', 'cpau-site' ) . '</li>';
	echo '<li>' . esc_html__( 'Install an SMTP plugin (for example WP Mail SMTP) so form emails are delivered, then send a test from each form.', 'cpau-site' ) . '</li>';
	echo '</ol></div>';
}

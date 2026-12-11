<?php
/**
 * Site header.
 *
 * @package CPAU
 */
?><!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="btn btn-help skip" href="#main"><?php esc_html_e( 'Skip to Content', 'cpau' ); ?></a>
<?php if ( get_theme_mod( 'cpau_show_notice', true ) ) : ?>
<p class="notice">Draft website for CPAU review. Anything tagged <span class="chip">Confirm</span> needs sign-off before launch. Items tagged <span class="chip">Sample</span> only show the layout.</p>
<?php endif; ?>
<?php if ( get_theme_mod( 'cpau_alert_on', true ) ) : ?>
<a class="alert-bar" href="<?php echo esc_url( get_theme_mod( 'cpau_alert_url' ) ? get_theme_mod( 'cpau_alert_url' ) : home_url( '/news-events/#acgmhc-2027' ) ); ?>"><span class="ab-dot" aria-hidden="true"></span><span class="ab-tag"><?php echo esc_html( get_theme_mod( 'cpau_alert_tag', 'Deadline' ) ); ?></span><span class="ab-text"><?php echo esc_html( get_theme_mod( 'cpau_alert_text', 'Early bird registration for ACGMHC 2027 closes 31 December 2026' ) ); ?></span><span class="ab-go"><?php esc_html_e( 'See Details →', 'cpau' ); ?></span></a>
<?php endif; ?>
<div class="utility"><div class="util-in">
	<a href="<?php echo esc_url( home_url( '/mycpau/' ) ); ?>"<?php echo is_page( 'mycpau' ) ? ' aria-current="page"' : ''; ?>><b>MyCPAU</b></a>
</div></div>
<header class="site-header">
	<div class="hd">
		<a class="brand" href="<?php echo esc_url( home_url( '/' ) ); ?>">
			<img src="<?php echo esc_url( get_template_directory_uri() . '/assets/img/cpau-logo-96.jpg' ); ?>" width="52" height="52" alt="CPAU logo">
			<b>Clinical Psychologists Association Uganda<small>Excellence in Clinical Psychology</small></b>
		</a>
		<?php
		wp_nav_menu(
			array(
				'theme_location'       => 'primary',
				'container'            => 'nav',
				'container_class'      => 'nav',
				'container_aria_label' => 'Main',
				'depth'                => 2,
				'fallback_cb'          => 'cpau_fallback_menu',
			)
		);
		?>
		<a class="btn btn-main btn-reg" href="<?php echo esc_url( home_url( '/register/' ) ); ?>"<?php echo is_page( 'register' ) ? ' aria-current="page"' : ''; ?>>Register Now</a>
	</div>
</header>

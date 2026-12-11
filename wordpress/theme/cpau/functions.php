<?php
/**
 * CPAU theme functions.
 *
 * On activation the theme creates the CPAU pages, sets the home page and builds the main menu.
 * The contact and membership forms are shortcodes that email CPAU through WordPress.
 *
 * @package CPAU
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'CPAU_VERSION', '1.8.1' );

/* ------------------------------------------------------------------ Setup */

add_action(
	'after_setup_theme',
	function () {
		add_theme_support( 'title-tag' );
		add_theme_support( 'post-thumbnails' );
		add_theme_support( 'responsive-embeds' );
		add_theme_support( 'html5', array( 'search-form', 'comment-form', 'gallery', 'caption', 'style', 'script' ) );
		register_nav_menus( array( 'primary' => __( 'Main menu', 'cpau' ) ) );
	}
);

add_action(
	'wp_enqueue_scripts',
	function () {
		$uri = get_template_directory_uri();
		wp_enqueue_style( 'cpau', $uri . '/assets/css/styles.css', array(), CPAU_VERSION );
		wp_enqueue_style( 'cpau-wp', get_stylesheet_uri(), array( 'cpau' ), CPAU_VERSION );
		wp_enqueue_script( 'cpau', $uri . '/assets/js/main.js', array(), CPAU_VERSION, true );
	}
);

/* ------------------------------------------------------------------ Head: icon, description, schema */

add_action(
	'wp_head',
	function () {
		$uri = get_template_directory_uri();
		// Inter is self-hosted in the theme (free, SIL Open Font License). Preload the main file so text shows in Inter straight away.
		echo '<link rel="preload" href="' . esc_url( $uri . '/assets/fonts/inter-latin-wght-normal.woff2' ) . '" as="font" type="font/woff2" crossorigin>' . "\n";
		if ( ! has_site_icon() ) {
			echo '<link rel="icon" type="image/png" sizes="32x32" href="' . esc_url( $uri . '/assets/img/favicon-32.png' ) . '">' . "\n";
			echo '<link rel="apple-touch-icon" href="' . esc_url( $uri . '/assets/img/apple-touch-icon.png' ) . '">' . "\n";
		}

		// Leave descriptions to an SEO plugin if one is active.
		$seo_plugin = defined( 'WPSEO_VERSION' ) || class_exists( 'RankMath' ) || defined( 'AIOSEO_VERSION' );
		if ( ! $seo_plugin && is_singular() ) {
			$desc = get_post_meta( get_queried_object_id(), '_cpau_description', true );
			if ( $desc ) {
				echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
			}
		}

		if ( is_front_page() ) {
			$schema = array(
				'@context'      => 'https://schema.org',
				'@type'         => 'Organization',
				'name'          => 'Clinical Psychologists Association Uganda',
				'alternateName' => 'CPAU',
				'slogan'        => 'Excellence in Clinical Psychology',
				'url'           => home_url( '/' ),
				'logo'          => $uri . '/assets/img/cpau-logo.jpg',
				'areaServed'    => 'Uganda',
			);
			echo '<script type="application/ld+json">' . wp_json_encode( $schema ) . '</script>' . "\n";
		}
	},
	1
);

/* ------------------------------------------------------------------ Customizer: draft notice and form email */

add_action(
	'customize_register',
	function ( $wp_customize ) {
		$wp_customize->add_section( 'cpau_options', array( 'title' => __( 'CPAU Settings', 'cpau' ), 'priority' => 30 ) );

		$wp_customize->add_setting( 'cpau_show_notice', array( 'default' => true, 'sanitize_callback' => 'wp_validate_boolean' ) );
		$wp_customize->add_control(
			'cpau_show_notice',
			array(
				'label'   => __( 'Show the draft notice bar at the top of every page', 'cpau' ),
				'section' => 'cpau_options',
				'type'    => 'checkbox',
			)
		);

		// Key notice bar: one short, clickable message for a deadline, the conference or the AGM.
		$wp_customize->add_setting( 'cpau_alert_on', array( 'default' => true, 'sanitize_callback' => 'wp_validate_boolean' ) );
		$wp_customize->add_control( 'cpau_alert_on', array( 'label' => __( 'Show the key notice bar', 'cpau' ), 'section' => 'cpau_options', 'type' => 'checkbox' ) );
		$wp_customize->add_setting( 'cpau_alert_tag', array( 'default' => 'Deadline', 'sanitize_callback' => 'sanitize_text_field' ) );
		$wp_customize->add_control( 'cpau_alert_tag', array( 'label' => __( 'Notice label (for example Deadline, AGM, Conference)', 'cpau' ), 'section' => 'cpau_options', 'type' => 'text' ) );
		$wp_customize->add_setting( 'cpau_alert_text', array( 'default' => 'Early bird registration for ACGMHC 2027 closes 31 December 2026', 'sanitize_callback' => 'sanitize_text_field' ) );
		$wp_customize->add_control( 'cpau_alert_text', array( 'label' => __( 'Notice message (one short line)', 'cpau' ), 'section' => 'cpau_options', 'type' => 'text' ) );
		$wp_customize->add_setting( 'cpau_alert_url', array( 'default' => '', 'sanitize_callback' => 'esc_url_raw' ) );
		$wp_customize->add_control( 'cpau_alert_url', array( 'label' => __( 'Where the notice links to', 'cpau' ), 'section' => 'cpau_options', 'type' => 'url' ) );

		$wp_customize->add_setting( 'cpau_form_email', array( 'default' => '', 'sanitize_callback' => 'sanitize_email' ) );
		$wp_customize->add_control(
			'cpau_form_email',
			array(
				'label'       => __( 'Email address that receives form messages', 'cpau' ),
				'description' => __( 'Use an official CPAU address. If empty, the site admin email is used.', 'cpau' ),
				'section'     => 'cpau_options',
				'type'        => 'email',
			)
		);

		$wp_customize->add_setting( 'cpau_erp_webhook', array( 'default' => '', 'sanitize_callback' => 'esc_url_raw' ) );
		$wp_customize->add_control(
			'cpau_erp_webhook',
			array(
				'label'       => __( 'ERP web address for form submissions', 'cpau' ),
				'description' => __( 'The Google Apps Script web app that writes each form into the ERP sheets. Leave empty to send email only.', 'cpau' ),
				'section'     => 'cpau_options',
				'type'        => 'url',
			)
		);
		$wp_customize->add_setting( 'cpau_erp_secret', array( 'default' => '', 'sanitize_callback' => 'sanitize_text_field' ) );
		$wp_customize->add_control(
			'cpau_erp_secret',
			array(
				'label'       => __( 'ERP shared secret', 'cpau' ),
				'description' => __( 'The same secret word set in the Apps Script, so the ERP only accepts forms from this website.', 'cpau' ),
				'section'     => 'cpau_options',
				'type'        => 'text',
			)
		);
	}
);

/* ------------------------------------------------------------------ Menu fallback */

/** The pages in the main menu, in order: slug => label. */
function cpau_menu_pages() {
	return array(
		'about'           => 'About',
		'what-we-do'      => 'What We Do',
		'membership'      => 'Membership',
		'advocacy'        => 'Advocacy + Events',
		'resources'       => 'Resources',
		'contact'         => 'Contact',
	);
}

/** Dropdown items: parent slug => array( child slug => label ). */
function cpau_menu_children() {
	return array(
		'membership' => array( 'cpd-supervision' => 'CPD & Supervision' ),
		'advocacy'   => array( 'advocacy' => 'Advocacy and Policy', 'news-events' => 'Events' ),
		'resources'  => array( 'get-help' => 'Get Help Now', 'how-are-you' => 'How\'s the Day Going?' ),
	);
}

/** Link for a menu item. The "how-are-you" item points at the check-in band on the home page. */
function cpau_menu_url( $slug ) {
	return 'how-are-you' === $slug ? home_url( '/#how-are-you' ) : home_url( '/' . $slug . '/' );
}

/** Used until a menu is assigned in Appearance > Menus. */
function cpau_fallback_menu() {
	echo '<nav class="nav" aria-label="Main"><ul>';
	foreach ( cpau_menu_pages() as $slug => $label ) {
		$current = is_page( $slug ) ? ' aria-current="page"' : '';
		$kids    = cpau_menu_children()[ $slug ] ?? array();
		echo '<li' . ( $kids ? ' class="menu-item-has-children"' : '' ) . '><a href="' . esc_url( home_url( '/' . $slug . '/' ) ) . '"' . $current . '>' . esc_html( $label ) . '</a>'; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
		if ( $kids ) {
			echo '<ul class="sub-menu">';
			foreach ( $kids as $kslug => $klabel ) {
				$kcur = is_page( $kslug ) ? ' aria-current="page"' : '';
				echo '<li><a href="' . esc_url( cpau_menu_url( $kslug ) ) . '"' . $kcur . '>' . esc_html( $klabel ) . '</a></li>'; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
			}
			echo '</ul>';
		}
		echo '</li>';
	}
	echo '</ul></nav>';
}

/* ------------------------------------------------------------------ Create pages on activation */

add_action( 'after_switch_theme', 'cpau_setup_site' );

/** After a theme update, add any new CPAU pages (existing pages are never overwritten). */
add_action(
	'admin_init',
	function () {
		if ( get_option( 'cpau_theme_version' ) !== CPAU_VERSION ) {
			cpau_setup_site();
			update_option( 'cpau_theme_version', CPAU_VERSION );
		}
	}
);

/** Creates any CPAU page that does not exist yet, then sets the home page and main menu. */
function cpau_setup_site() {
	$dir   = get_template_directory();
	$pages = json_decode( (string) file_get_contents( $dir . '/content/pages.json' ), true ); // phpcs:ignore WordPress.WP.AlternativeFunctions.file_get_contents_file_get_contents
	if ( ! is_array( $pages ) ) {
		return;
	}

	$ids = array();
	kses_remove_filters(); // The page layouts use classes and attributes that post filters would strip.
	foreach ( $pages as $p ) {
		$existing = get_page_by_path( $p['slug'] );
		if ( $existing ) {
			$ids[ $p['slug'] ] = $existing->ID;
			continue;
		}
		$content = (string) file_get_contents( $dir . '/content/' . $p['file'] ); // phpcs:ignore WordPress.WP.AlternativeFunctions.file_get_contents_file_get_contents
		$content = str_replace(
			array( '{{home}}', '{{theme}}' ),
			array( untrailingslashit( home_url() ), get_template_directory_uri() ),
			$content
		);
		$id = wp_insert_post(
			array(
				'post_type'    => 'page',
				'post_status'  => 'publish',
				'post_title'   => $p['title'],
				'post_name'    => $p['slug'],
				'post_content' => wp_slash( $content ),
			)
		);
		if ( $id && ! is_wp_error( $id ) ) {
			update_post_meta( $id, '_cpau_description', $p['description'] );
			$ids[ $p['slug'] ] = $id;
		}
	}
	kses_init_filters();

	if ( isset( $ids['home'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $ids['home'] );
	}
	if ( isset( $ids['privacy'] ) ) {
		update_option( 'wp_page_for_privacy_policy', $ids['privacy'] );
	}

	$locations = get_theme_mod( 'nav_menu_locations', array() );
	if ( empty( $locations['primary'] ) ) {
		$menu_id = wp_create_nav_menu( 'CPAU main menu' );
		if ( ! is_wp_error( $menu_id ) ) {
			foreach ( cpau_menu_pages() as $slug => $label ) {
				if ( isset( $ids[ $slug ] ) ) {
					$parent = wp_update_nav_menu_item(
						$menu_id,
						0,
						array(
							'menu-item-title'     => $label,
							'menu-item-object'    => 'page',
							'menu-item-object-id' => $ids[ $slug ],
							'menu-item-type'      => 'post_type',
							'menu-item-status'    => 'publish',
						)
					);
					foreach ( cpau_menu_children()[ $slug ] ?? array() as $kslug => $klabel ) {
						if ( is_wp_error( $parent ) ) {
							continue;
						}
						if ( isset( $ids[ $kslug ] ) ) {
							wp_update_nav_menu_item(
								$menu_id,
								0,
								array(
									'menu-item-title'     => $klabel,
									'menu-item-object'    => 'page',
									'menu-item-object-id' => $ids[ $kslug ],
									'menu-item-type'      => 'post_type',
									'menu-item-status'    => 'publish',
									'menu-item-parent-id' => $parent,
								)
							);
						} elseif ( 'how-are-you' === $kslug ) {
							wp_update_nav_menu_item(
								$menu_id,
								0,
								array(
									'menu-item-title'     => $klabel,
									'menu-item-type'      => 'custom',
									'menu-item-url'       => cpau_menu_url( $kslug ),
									'menu-item-status'    => 'publish',
									'menu-item-parent-id' => $parent,
								)
							);
						}
					}
				}
			}
			$locations['primary'] = $menu_id;
			set_theme_mod( 'nav_menu_locations', $locations );
		}
	}
	flush_rewrite_rules();
	set_transient( 'cpau_setup_done', count( $ids ), 60 );
}

add_action(
	'admin_notices',
	function () {
		$count = get_transient( 'cpau_setup_done' );
		if ( false === $count ) {
			return;
		}
		delete_transient( 'cpau_setup_done' );
		echo '<div class="notice notice-success is-dismissible"><p>' .
			esc_html( sprintf( 'CPAU theme is active. %d pages are ready under Pages, the home page is set, and the main menu is built. Set the form email under Appearance > Customize > CPAU settings.', (int) $count ) ) .
			'</p></div>';
	}
);

/* ------------------------------------------------------------------ Forms */

/** Shortcode: [cpau_form type="contact"] or [cpau_form type="membership"]. */
function cpau_form_shortcode( $atts ) {
	$atts = shortcode_atts( array( 'type' => 'contact' ), $atts, 'cpau_form' );
	$type = in_array( $atts['type'], array( 'contact', 'membership', 'committee', 'merch', 'register', 'checkin', 'newsletter' ), true ) ? $atts['type'] : 'contact';
	$file = get_template_directory() . '/parts/form-' . $type . '.html';
	if ( ! file_exists( $file ) ) {
		return '';
	}
	$html = (string) file_get_contents( $file ); // phpcs:ignore WordPress.WP.AlternativeFunctions.file_get_contents_file_get_contents

	$hidden  = '<input type="hidden" name="action" value="cpau_form">';
	$hidden .= '<input type="hidden" name="form_type" value="' . esc_attr( $type ) . '">';
	$hidden .= wp_nonce_field( 'cpau_form', 'cpau_nonce', true, false );

	$status = '<p class="form-status" role="status"></p>';
	// phpcs:disable WordPress.Security.NonceVerification.Recommended
	if ( isset( $_GET['cpau_sent'] ) && $type === $_GET['cpau_sent'] ) {
		$thanks = array(
			'membership' => 'Thank you. Your MyCPAU account is set up, and the Membership and Welfare Committee will review your application and email you.',
			'committee'  => 'Thank you. We have your expression of interest and the Executive Committee will reply by email.',
			'merch'      => 'Thank you. We have your order and will reply to confirm it.',
			'register'   => 'Thank you. You are registered and we will email you a confirmation.',
			'checkin'    => 'You are signed in. Enjoy the session!',
			'contact'    => 'Thank you. We have your message and will reply by email.',
			'newsletter' => 'Thank you. You are now subscribed to The CPAU Brief.',
		);
		$status = '<p class="form-status show" role="status">' . esc_html( $thanks[ $type ] ) . '</p>';
	} elseif ( isset( $_GET['cpau_error'] ) && $type === $_GET['cpau_error'] ) {
		$status = '<p class="form-status show" role="status">Something went wrong and your message was not sent. Please check the form and try again.</p>';
	}
	// phpcs:enable

	$html = str_replace(
		array( '{{action}}', '<!--cpau-hidden-->', '<p class="form-status" role="status"></p>', '{{home}}' ),
		array( esc_url( admin_url( 'admin-post.php' ) ), $hidden, $status, untrailingslashit( home_url() ) ),
		$html
	);
	return $html;
}
add_shortcode( 'cpau_form', 'cpau_form_shortcode' );

/** Handles both forms: checks them, emails CPAU, then returns the visitor to the page. */
function cpau_handle_form() {
	$type = isset( $_POST['form_type'] ) ? sanitize_key( wp_unslash( $_POST['form_type'] ) ) : 'contact';
	$type = in_array( $type, array( 'contact', 'membership', 'committee', 'merch', 'register', 'checkin', 'newsletter' ), true ) ? $type : 'contact';
	$back = wp_validate_redirect( wp_get_referer(), home_url( '/' ) );
	$back = remove_query_arg( array( 'cpau_sent', 'cpau_error' ), $back );

	$nonce = isset( $_POST['cpau_nonce'] ) ? sanitize_text_field( wp_unslash( $_POST['cpau_nonce'] ) ) : '';
	if ( ! wp_verify_nonce( $nonce, 'cpau_form' ) ) {
		wp_safe_redirect( add_query_arg( 'cpau_error', $type, $back ) . '#cpau-form-' . $type );
		exit;
	}

	// Spam trap: people never fill the hidden "website" field.
	if ( ! empty( $_POST['website'] ) ) {
		wp_safe_redirect( add_query_arg( 'cpau_sent', $type, $back ) . '#cpau-form-' . $type );
		exit;
	}

	$name    = isset( $_POST['name'] ) ? sanitize_text_field( wp_unslash( $_POST['name'] ) ) : '';
	$email   = isset( $_POST['email'] ) ? sanitize_email( wp_unslash( $_POST['email'] ) ) : '';
	$consent = ! empty( $_POST['consent'] );

	$lines = array();
	$files = array();
	$pass  = '';
	if ( 'membership' === $type ) {
		$map = array(
			'membership_type' => 'Membership type',
			'country'         => 'Country of origin',
			'id_number'       => 'National ID or passport number',
			'phone'           => 'Phone',
			'phone_office'    => 'Office Telephone',
			'address'         => 'Physical Address',
			'org_name'        => 'Organisation',
			'org_type'        => 'Organisation type',
			'org_reg_no'      => 'Organisation registration number',
			'contact_role'    => 'Contact person role',
			'region'          => 'Region',
			'district'        => 'District',
			'city_country'    => 'City and country',
			'degree_level'    => 'Highest Degree Attained',
			'degree_name'     => 'Name of Degree',
			'qualification'   => 'Highest Qualification',
			'graduation_year' => 'Year of Graduation',
			'expected_year'   => 'Expected Year of Completion',
			'university'      => 'University',
			'occupation'      => 'Current Occupation',
			'employer'        => 'Employer or Place of Work',
			'registration_no' => 'Professional Registration or Practising Certificate Number',
		);
		foreach ( $map as $key => $label ) {
			if ( isset( $_POST[ $key ] ) && '' !== $_POST[ $key ] ) {
				$lines[ $label ] = sanitize_text_field( wp_unslash( $_POST[ $key ] ) );
			}
		}
		if ( ! empty( $_POST['committees'] ) && is_array( $_POST['committees'] ) ) {
			$lines['Committee interest'] = implode( '; ', array_map( 'sanitize_text_field', wp_unslash( $_POST['committees'] ) ) );
		}
		$mtype     = $lines['Membership type'] ?? '';
		$corporate = 'Corporate Member' === $mtype;
		$pass      = isset( $_POST['password'] ) ? (string) wp_unslash( $_POST['password'] ) : ''; // phpcs:ignore -- passwords are not sanitised
		$pass2     = isset( $_POST['password_confirm'] ) ? (string) wp_unslash( $_POST['password_confirm'] ) : ''; // phpcs:ignore
		$needed    = $corporate ? array( 'doc_org_registration', 'doc_authorisation' ) : array( 'doc_id', 'doc_transcripts', 'doc_photo', 'doc_signature', 'doc_cv', 'doc_degree' );
		$files     = cpau_collect_uploads( $needed );
		$ok        = in_array( $mtype, array( 'Full Member', 'Student Member', 'Affiliate Member', 'Corporate Member' ), true )
			&& ! empty( $lines['Phone'] )
			&& strlen( $pass ) >= 8 && $pass === $pass2
			&& ! email_exists( $email ) && ! username_exists( $email )
			&& ! empty( $_POST['declaration'] )
			&& ! is_wp_error( $files );
		$subject   = 'New membership application (' . $mtype . '): ' . $name;
	} elseif ( 'committee' === $type ) {
		$fields = array(
			'member_no'         => 'CPAU membership number',
			'phone'             => 'Phone',
			'position'          => 'Current position and organisation',
			'region'            => 'Region',
			'membership_status' => 'CPAU membership',
			'committee'         => 'Committee',
		);
		foreach ( $fields as $key => $label ) {
			$lines[ $label ] = isset( $_POST[ $key ] ) ? sanitize_text_field( wp_unslash( $_POST[ $key ] ) ) : '';
		}
		$lines['Skills and experience'] = isset( $_POST['skills'] ) ? sanitize_textarea_field( wp_unslash( $_POST['skills'] ) ) : '';
		$lines['Motivation']            = isset( $_POST['motivation'] ) ? sanitize_textarea_field( wp_unslash( $_POST['motivation'] ) ) : '';
		$lines['Personal statement']    = isset( $_POST['statement'] ) ? sanitize_textarea_field( wp_unslash( $_POST['statement'] ) ) : '';
		$lines['Available monthly']     = ! empty( $_POST['available'] ) ? 'yes' : 'no';
		$ok                             = '' !== $lines['Committee'] && '' !== $lines['Phone'] && '' !== $lines['Personal statement'] && ! empty( $_POST['available'] );
		$subject                        = 'Committee expression of interest (' . $lines['Committee'] . '): ' . $name;
	} elseif ( 'register' === $type || 'checkin' === $type ) {
		foreach ( array( 'session' => 'Session', 'phone' => 'Phone', 'member_status' => 'Membership', 'member_no' => 'CPAU membership number' ) as $key => $label ) {
			if ( isset( $_POST[ $key ] ) ) {
				$lines[ $label ] = sanitize_text_field( wp_unslash( $_POST[ $key ] ) );
			}
		}
		$lines['Signed in at'] = 'checkin' === $type ? current_time( 'mysql' ) : '';
		$ok                    = ! empty( $lines['Session'] ) && ( 'checkin' === $type || ! empty( $lines['Phone'] ) );
		$subject               = ( 'checkin' === $type ? 'Attendance' : 'Session registration' ) . ' (' . ( $lines['Session'] ?? '' ) . '): ' . $name;
	} elseif ( 'newsletter' === $type ) {
		$lines['I am a']     = isset( $_POST['audience'] ) ? sanitize_text_field( wp_unslash( $_POST['audience'] ) ) : '';
		$lines['Subscribed'] = current_time( 'mysql' );
		$ok                  = true;
		$subject             = 'New subscriber to The CPAU Brief: ' . $name;
	} elseif ( 'merch' === $type ) {
		$lines['Phone']    = isset( $_POST['phone'] ) ? sanitize_text_field( wp_unslash( $_POST['phone'] ) ) : '';
		$lines['Item']     = isset( $_POST['item'] ) ? sanitize_text_field( wp_unslash( $_POST['item'] ) ) : '';
		$lines['Size']     = isset( $_POST['size'] ) ? sanitize_text_field( wp_unslash( $_POST['size'] ) ) : '';
		$lines['Quantity'] = isset( $_POST['quantity'] ) ? (string) absint( $_POST['quantity'] ) : '';
		$ok                = '' !== $lines['Item'] && '' !== $lines['Size'] && (int) $lines['Quantity'] > 0;
		$subject           = 'Merch order: ' . $name;
	} else {
		$lines['Topic']   = isset( $_POST['topic'] ) ? sanitize_text_field( wp_unslash( $_POST['topic'] ) ) : '';
		$lines['Message'] = isset( $_POST['message'] ) ? sanitize_textarea_field( wp_unslash( $_POST['message'] ) ) : '';
		$ok               = '' !== $lines['Message'];
		$subject          = 'New message (' . $lines['Topic'] . '): ' . $name;
	}

	if ( '' === $name || ! is_email( $email ) || ! $consent || ! $ok ) {
		cpau_cleanup_uploads( $files );
		wp_safe_redirect( add_query_arg( 'cpau_error', $type, $back ) . '#cpau-form-' . $type );
		exit;
	}

	// Membership: create the MyCPAU account (pending review). The password never goes into email or the ERP.
	if ( 'membership' === $type ) {
		$user_id = wp_insert_user(
			array(
				'user_login'   => $email,
				'user_email'   => $email,
				'user_pass'    => $pass,
				'display_name' => $name,
				'role'         => 'subscriber',
			)
		);
		if ( is_wp_error( $user_id ) ) {
			cpau_cleanup_uploads( $files );
			wp_safe_redirect( add_query_arg( 'cpau_error', $type, $back ) . '#cpau-form-' . $type );
			exit;
		}
		update_user_meta( $user_id, 'cpau_membership_type', $lines['Membership type'] );
		update_user_meta( $user_id, 'cpau_membership_status', 'Pending review' );
		$lines['MyCPAU account'] = 'Created, pending review';
		$lines['Documents']      = implode( '; ', array_keys( $files ) );
	}

	$to   = get_theme_mod( 'cpau_form_email' );
	$to   = is_email( $to ) ? $to : get_option( 'admin_email' );
	$body = "Name: $name\nEmail: $email\n";
	foreach ( $lines as $label => $value ) {
		$body .= "$label: $value\n";
	}
	$body .= "\nConsent to use these details: yes\nSent from: $back\n";

	$sent = wp_mail( $to, '[CPAU website] ' . $subject, $body, array( 'Reply-To: ' . $name . ' <' . $email . '>' ), is_array( $files ) ? array_values( $files ) : array() );
	cpau_cleanup_uploads( $files ); // documents travel only as email attachments and are not kept on the web server

	cpau_send_to_erp( $type, $name, $email, $lines );

	$arg = $sent ? 'cpau_sent' : 'cpau_error';
	wp_safe_redirect( add_query_arg( $arg, $type, $back ) . '#cpau-form-' . $type );
	exit;
}
add_action( 'admin_post_cpau_form', 'cpau_handle_form' );

/**
 * Checks uploaded documents: PDF, JPG or PNG, up to 3 MB each. Required ones must be present.
 * Returns array( label => temporary path ) or a WP_Error.
 */
function cpau_collect_uploads( $required ) {
	$labels = array(
		'doc_id'               => 'National ID or Passport',
		'doc_transcripts'      => 'Transcripts',
		'doc_photo'            => 'Passport Photo',
		'doc_signature'        => 'Signature',
		'doc_cv'               => 'CV',
		'doc_degree'           => 'Degree Certificate or School Letter',
		'doc_org_registration' => 'Certificate of registration',
		'doc_authorisation'    => 'Letter of authorisation',
		'doc_other'            => 'Other document',
	);
	$types  = array( 'pdf' => 'application/pdf', 'jpg|jpeg' => 'image/jpeg', 'png' => 'image/png' );
	$out    = array();
	foreach ( $labels as $key => $label ) {
		if ( empty( $_FILES[ $key ] ) || UPLOAD_ERR_NO_FILE === $_FILES[ $key ]['error'] ) {
			if ( in_array( $key, $required, true ) ) {
				cpau_cleanup_uploads( $out );
				return new WP_Error( 'missing', $label );
			}
			continue;
		}
		$f = $_FILES[ $key ]; // phpcs:ignore
		$check = wp_check_filetype_and_ext( $f['tmp_name'], $f['name'], $types );
		if ( UPLOAD_ERR_OK !== $f['error'] || $f['size'] > 3 * MB_IN_BYTES || empty( $check['ext'] ) || ! is_uploaded_file( $f['tmp_name'] ) ) {
			cpau_cleanup_uploads( $out );
			return new WP_Error( 'bad_file', $label );
		}
		$dest = trailingslashit( get_temp_dir() ) . 'cpau-' . wp_generate_password( 10, false ) . '-' . sanitize_file_name( $f['name'] );
		if ( ! move_uploaded_file( $f['tmp_name'], $dest ) ) {
			cpau_cleanup_uploads( $out );
			return new WP_Error( 'move', $label );
		}
		$out[ $label ] = $dest;
	}
	return $out;
}

function cpau_cleanup_uploads( $files ) {
	if ( is_array( $files ) ) {
		foreach ( $files as $path ) {
			if ( is_string( $path ) && file_exists( $path ) ) {
				wp_delete_file( $path );
			}
		}
	}
}

/** MyCPAU: sign-in form, or a simple account summary once signed in. */
add_shortcode(
	'cpau_mycpau',
	function () {
		$here = get_permalink();
		if ( is_user_logged_in() ) {
			$u      = wp_get_current_user();
			$status = get_user_meta( $u->ID, 'cpau_membership_status', true );
			$mtype  = get_user_meta( $u->ID, 'cpau_membership_type', true );
			return '<div class="panel-cta"><h2>Welcome, ' . esc_html( $u->display_name ) . '</h2>'
				. '<p>Membership: <b>' . esc_html( $mtype ? $mtype : 'Not set' ) . '</b><br>Status: <b>' . esc_html( $status ? $status : 'Pending review' ) . '</b></p>'
				. '<p class="small">Payments, receipts, your certificate and your CPD record will appear here once the member portal is connected</p>'
				. '<div class="actions"><a class="btn btn-line" href="' . esc_url( wp_logout_url( $here ) ) . '">Sign Out</a></div></div>';
		}
		$error = isset( $_GET['login'] ) ? '<p class="form-status show" role="status">That email and password don\'t match. Please try again.</p>' : ''; // phpcs:ignore
		return '<form class="form signin" method="post" action="' . esc_url( site_url( 'wp-login.php', 'login_post' ) ) . '" aria-labelledby="signin">'
			. '<h2 id="signin">Sign in to MyCPAU</h2>' . $error
			. '<div><label for="s-email">Email Address</label><input id="s-email" name="log" type="email" autocomplete="email" required></div>'
			. '<div><label for="s-pass">Password</label><input id="s-pass" name="pwd" type="password" autocomplete="current-password" required></div>'
			. '<label class="check" for="s-keep"><input id="s-keep" name="rememberme" type="checkbox" value="forever"><span>Keep me signed in on this device</span></label>'
			. '<input type="hidden" name="redirect_to" value="' . esc_url( $here ) . '">'
			. '<button class="btn btn-main" type="submit" style="justify-self:start">Sign In</button>'
			. '<p class="small"><a href="' . esc_url( wp_lostpassword_url( $here ) ) . '">Forgotten your password?</a> · New to CPAU? <a href="' . esc_url( home_url( '/register/' ) ) . '">Register Now</a></p>'
			. '</form>';
	}
);

/* Members never see the WordPress dashboard or admin bar; they stay in MyCPAU. */
add_filter( 'show_admin_bar', function ( $show ) { return current_user_can( 'edit_posts' ) ? $show : false; } );
add_filter(
	'login_redirect',
	function ( $to, $requested, $user ) {
		if ( $user instanceof WP_User && ! user_can( $user, 'edit_posts' ) ) {
			return home_url( '/mycpau/' );
		}
		return $to;
	},
	10,
	3
);
add_action(
	'wp_login_failed',
	function () {
		$ref = wp_get_referer();
		if ( $ref && false !== strpos( $ref, '/mycpau' ) ) {
			wp_safe_redirect( add_query_arg( 'login', 'failed', remove_query_arg( 'login', $ref ) ) );
			exit;
		}
	}
);

/**
 * Sends every form submission to the CPAU ERP as JSON, if a web address is set in
 * Appearance > Customize > CPAU settings. See docs/erp-connection.md in the website source.
 * The email to CPAU is still sent either way, so nothing is lost if the ERP is down.
 */
function cpau_send_to_erp( $type, $name, $email, $lines ) {
	$url = get_theme_mod( 'cpau_erp_webhook' );
	if ( ! $url || ! wp_http_validate_url( $url ) ) {
		return;
	}
	wp_remote_post(
		$url,
		array(
			'timeout'  => 8,
			'blocking' => false,
			'headers'  => array( 'Content-Type' => 'application/json' ),
			'body'     => wp_json_encode(
				array(
					'secret'       => (string) get_theme_mod( 'cpau_erp_secret' ),
					'form'         => $type,
					'submitted_at' => current_time( 'c' ),
					'name'         => $name,
					'email'        => $email,
					'fields'       => $lines,
				)
			),
		)
	);
}
add_action( 'admin_post_nopriv_cpau_form', 'cpau_handle_form' );

/** True when the page content already carries its own green hero band. */
function cpau_has_hero( $post_id = null ) {
	return false !== strpos( (string) get_post_field( 'post_content', $post_id ), 'band hero' );
}

/**
 * A menu link to a section of a page (such as /#how-are-you) should not mark
 * its parent as the current page.
 */
add_filter(
	'nav_menu_css_class',
	function ( $classes, $item ) {
		if ( 'custom' === $item->type && false !== strpos( (string) $item->url, '#' ) ) {
			$classes = array_diff( $classes, array( 'current-menu-item', 'current_page_item', 'current-menu-ancestor', 'current-menu-parent', 'current_page_parent', 'current_page_ancestor' ) );
		}
		return $classes;
	},
	10,
	2
);
add_filter(
	'nav_menu_link_attributes',
	function ( $atts, $item ) {
		if ( 'custom' === $item->type && false !== strpos( (string) $item->url, '#' ) ) {
			unset( $atts['aria-current'] );
		}
		return $atts;
	},
	10,
	2
);
add_filter(
	'wp_nav_menu_objects',
	function ( $items ) {
		$drop    = array( 'current-menu-parent', 'current-menu-ancestor', 'current_page_parent', 'current_page_ancestor' );
		$parents = array();
		foreach ( $items as $item ) {
			if ( 'custom' === $item->type && false !== strpos( (string) $item->url, '#' ) && $item->current ) {
				$item->current = false;
				$parents[]     = (int) $item->menu_item_parent;
			}
		}
		foreach ( $items as $item ) {
			if ( in_array( (int) $item->ID, $parents, true ) ) {
				$other = false;
				foreach ( $items as $kid ) {
					if ( (int) $kid->menu_item_parent === (int) $item->ID && $kid->current ) {
						$other = true;
					}
				}
				if ( ! $other ) {
					$item->classes               = array_diff( (array) $item->classes, $drop );
					$item->current_item_parent   = false;
					$item->current_item_ancestor = false;
				}
			}
		}
		return $items;
	}
);

/**
 * News categories linked from News and Events ("Stay Connected").
 * Created once; posts filed under them appear at /category/<slug>/.
 */
function cpau_ensure_news_categories() {
	$cats = array(
		'official-statements'         => 'Official Statements',
		'agm-notices'                 => 'AGM Notices',
		'cpd-workshops'               => 'CPD Workshops',
		'national-conference-updates' => 'National Conference Updates',
	);
	foreach ( $cats as $slug => $name ) {
		if ( ! term_exists( $slug, 'category' ) ) {
			wp_insert_term( $name, 'category', array( 'slug' => $slug ) );
		}
	}
}
add_action( 'after_switch_theme', 'cpau_ensure_news_categories' );
add_action( 'admin_init', 'cpau_ensure_news_categories' );

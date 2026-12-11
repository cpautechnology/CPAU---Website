<?php
/**
 * Page not found.
 *
 * @package CPAU
 */

get_header();
?>
<main id="main">
	<section class="band hero" aria-labelledby="page-title">
		<div class="wrap">
			<h1 id="page-title">Page Not Found</h1>
			<p>Sorry, we can't find that page. It may have moved.</p>
		</div>
	</section>
	<section class="band" aria-label="Where to go next">
		<div class="wrap actions">
			<a class="btn btn-help" href="<?php echo esc_url( home_url( '/get-help/' ) ); ?>">Get Help Now</a>
			<a class="btn btn-main" href="<?php echo esc_url( home_url( '/' ) ); ?>">Go to the Home Page</a>
		</div>
	</section>
</main>
<?php
get_footer();

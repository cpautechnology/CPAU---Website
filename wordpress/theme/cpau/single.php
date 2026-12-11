<?php
/**
 * Single news post.
 *
 * @package CPAU
 */

get_header();
?>
<main id="main">
<?php
while ( have_posts() ) :
	the_post();
	?>
	<section class="band hero" aria-labelledby="page-title">
		<div class="wrap">
			<p class="crumbs"><a href="<?php echo esc_url( home_url( '/news-events/' ) ); ?>">News and Events</a> / <?php echo esc_html( get_the_date( 'j F Y' ) ); ?></p>
			<h1 id="page-title"><?php the_title(); ?></h1>
		</div>
	</section>
	<article class="band"><div class="wrap entry">
		<?php if ( has_post_thumbnail() ) { the_post_thumbnail( 'large' ); } ?>
		<?php the_content(); ?>
	</div></article>
	<?php
endwhile;
?>
<section class="band tint" aria-label="Urgent help">
	<div class="wrap help-strip">
		<p><b>Need help now?</b> In an emergency call 999 or 112. For free, confidential support call Mental Health Uganda on 0800 21 21 21.</p>
		<a class="btn btn-help" href="<?php echo esc_url( home_url( '/get-help/' ) ); ?>">Get Help Now</a>
	</div>
</section>
</main>
<?php
get_footer();

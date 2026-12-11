<?php
/**
 * Pages. CPAU pages carry their own hero band; other pages get a standard one.
 *
 * @package CPAU
 */

get_header();
?>
<main id="main">
<?php
while ( have_posts() ) :
	the_post();
	if ( cpau_has_hero() ) :
		the_content();
	else :
		?>
		<section class="band hero" aria-labelledby="page-title">
			<div class="wrap">
				<p class="crumbs"><a href="<?php echo esc_url( home_url( '/' ) ); ?>">Home</a> / <?php the_title(); ?></p>
				<h1 id="page-title"><?php the_title(); ?></h1>
			</div>
		</section>
		<section class="band"><div class="wrap entry"><?php the_content(); ?></div></section>
		<?php
	endif;
endwhile;
?>
</main>
<?php
get_footer();

<?php
/**
 * Fallback template: lists posts (news) and search results.
 *
 * @package CPAU
 */

get_header();
?>
<main id="main">
	<section class="band hero" aria-labelledby="page-title">
		<div class="wrap">
			<h1 id="page-title"><?php echo is_search() ? esc_html( 'Search Results' ) : esc_html( wp_strip_all_tags( get_the_archive_title() ? get_the_archive_title() : 'News' ) ); ?></h1>
		</div>
	</section>
	<section class="band">
		<div class="wrap">
			<?php if ( have_posts() ) : ?>
				<div class="post-list">
				<?php
				while ( have_posts() ) :
					the_post();
					?>
					<a class="card" href="<?php the_permalink(); ?>">
						<span class="meta"><?php echo esc_html( get_the_date( 'j F Y' ) ); ?></span>
						<h2 style="font-size:20px"><?php the_title(); ?></h2>
						<span><?php echo esc_html( wp_trim_words( get_the_excerpt(), 24 ) ); ?></span>
					</a>
				<?php endwhile; ?>
				</div>
				<div class="pagination"><?php echo wp_kses_post( paginate_links() ); ?></div>
			<?php else : ?>
				<p>Nothing here yet.</p>
			<?php endif; ?>
		</div>
	</section>
</main>
<?php
get_footer();

<?php
/**
 * Site footer.
 *
 * @package CPAU
 */

$cpau_link = function ( $slug ) {
	return esc_url( home_url( '/' . $slug ) );
};
?>
<footer class="site-footer band">
	<div class="wrap">
		<div class="fgrid">
			<div>
				<h2>CPAU</h2>
				<p>The national association for clinical psychologists in Uganda</p>
				<p><i>Excellence in Clinical Psychology</i></p>
				<p><a href="mailto:associationofugandaclinicalpsy@gmail.com">associationofugandaclinicalpsy@gmail.com</a><br><a href="tel:+256772429712">+256 772 429 712</a><br><a href="tel:+256790411240">+256 790 411 240</a><br>P.O. Box 1515, Mbalwa – Namugongo</p>
				<p><a href="https://x.com/Uganda_CPAU" rel="noopener">X: @Uganda_CPAU</a> · <a href="https://ug.linkedin.com/in/clinical-psychologists-association-uganda-05a7a33a9" rel="noopener">LinkedIn</a></p>
			</div>
			<div>
				<h2>For the Public</h2>
				<ul>
					<li><a href="<?php echo $cpau_link( 'get-help/' ); // phpcs:ignore ?>">Get Help Now</a></li>
					<li><a href="<?php echo $cpau_link( 'find-a-psychologist/' ); // phpcs:ignore ?>">Find a Clinical Psychologist</a></li>
					<li><a href="<?php echo $cpau_link( 'what-we-do/#roles' ); // phpcs:ignore ?>">Who Does What in Mental Health</a></li>
					<li><a href="<?php echo $cpau_link( 'news-events/' ); // phpcs:ignore ?>">News and Events</a></li>
					<li><a href="<?php echo $cpau_link( 'news-events/#brief' ); // phpcs:ignore ?>">The CPAU Brief</a></li>
					<li><a href="<?php echo $cpau_link( 'gallery/' ); // phpcs:ignore ?>">Gallery</a></li>
					<li><a href="<?php echo $cpau_link( 'merch/' ); // phpcs:ignore ?>">Merch</a></li>
				</ul>
			</div>
			<div>
				<h2>For Psychologists</h2>
				<ul>
					<li><a href="<?php echo $cpau_link( 'membership/' ); // phpcs:ignore ?>">Membership</a></li>
					<li><a href="<?php echo $cpau_link( 'cpd-supervision/' ); // phpcs:ignore ?>">CPD and Supervision</a></li>
					<li><a href="<?php echo $cpau_link( 'register/' ); // phpcs:ignore ?>">Register Now</a></li>
					<li><a href="<?php echo $cpau_link( 'mycpau/' ); // phpcs:ignore ?>">MyCPAU</a></li>
					<li><a href="<?php echo $cpau_link( 'committees/' ); // phpcs:ignore ?>">Committees</a></li>
					<li><a href="<?php echo $cpau_link( 'about/#governance' ); // phpcs:ignore ?>">Governance and AGM</a></li>
					<li><a href="<?php echo $cpau_link( 'advocacy/' ); // phpcs:ignore ?>">Advocacy</a></li>
				</ul>
			</div>
			<div>
				<h2>In an Emergency</h2>
				<p>Call <b>999 or 112</b><br>Mental Health Uganda helpline: <b>0800 21 21 21</b> (toll-free)</p>
				<p><a href="<?php echo $cpau_link( 'contact/' ); // phpcs:ignore ?>">Contact CPAU</a></p>
			</div>
		</div>
		<div class="fine">
			<p>CPAU is a professional association and does not provide crisis services. Information on this site does not replace assessment or care from a qualified professional</p>
			<div class="copy-row">
				<p><a href="<?php echo esc_url( get_privacy_policy_url() ? get_privacy_policy_url() : home_url( '/privacy/' ) ); ?>">Privacy Policy</a> · © <?php echo esc_html( gmdate( 'Y' ) ); ?> Clinical Psychologists Association Uganda (CPAU)</p>
				<iframe class="maker" src="<?php echo esc_url( get_template_directory_uri() . '/assets/midasrdt/MidasRDT-interactive.html' ); ?>" title="Created &amp; Gifted by MidāsRDT" width="214" height="44" loading="lazy"></iframe>
			</div>
		</div>
	</div>
</footer>
<a class="feel-fab" href="<?php echo esc_url( home_url( '/#how-are-you' ) ); ?>"><span aria-hidden="true">💬</span><span>How's the Day Going?</span></a>
<?php wp_footer(); ?>
</body>
</html>

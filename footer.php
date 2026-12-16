<footer class="site-footer">
    <div class="site-footer__inner">
        <?php
        wp_nav_menu([
            'theme_location' => 'footer',
            'container'      => 'nav',
            'container_class'=> 'footer-navigation',
            'fallback_cb'    => false,
        ]);
        ?>
        <p>&copy; <?php echo esc_html((string) gmdate('Y')); ?> Reinar Marketing</p>
    </div>
</footer>
</div>
<?php wp_footer(); ?>
</body>
</html>

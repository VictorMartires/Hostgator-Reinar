<?php
if (! defined('ABSPATH')) {
    exit;
}
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
    <meta charset="<?php bloginfo('charset'); ?>">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="screen-reader-text" href="#primary"><?php esc_html_e('Pular para o conteúdo', 'reinar-marketing'); ?></a>
<div class="site-shell">
<header class="site-header">
    <div class="site-header__inner">
        <?php if (has_custom_logo()) : the_custom_logo(); else : ?>
            <a href="<?php echo esc_url(home_url('/')); ?>" rel="home">Reinar Marketing</a>
        <?php endif; ?>
        <?php
        wp_nav_menu([
            'theme_location' => 'primary',
            'container'      => 'nav',
            'container_class'=> 'site-navigation',
            'fallback_cb'    => false,
        ]);
        ?>
    </div>
</header>

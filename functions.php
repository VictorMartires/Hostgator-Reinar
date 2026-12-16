<?php
/**
 * Reinar Marketing — tema próprio.
 *
 * Este scaffold é destinado a staging durante a migração do site estático.
 * Não contém credenciais, endpoint de leads ou dados de produção.
 */

declare(strict_types=1);

if (! defined('ABSPATH')) {
    exit;
}

function reinar_marketing_setup(): void {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('custom-logo', [
        'height'      => 120,
        'width'       => 420,
        'flex-height' => true,
        'flex-width'  => true,
    ]);
    add_theme_support('html5', [
        'search-form',
        'comment-form',
        'comment-list',
        'gallery',
        'caption',
        'style',
        'script',
    ]);

    register_nav_menus([
        'primary' => __('Menu principal', 'reinar-marketing'),
        'footer'  => __('Menu do rodapé', 'reinar-marketing'),
    ]);
}
add_action('after_setup_theme', 'reinar_marketing_setup');

function reinar_marketing_enqueue_assets(): void {
    $theme_uri  = get_template_directory_uri();
    $theme_path = get_template_directory();
    $version    = wp_get_theme()->get('Version');

    wp_enqueue_style(
        'reinar-marketing',
        $theme_uri . '/style.css',
        [],
        $version
    );

    $script_path = $theme_path . '/assets/site.js';
    if (file_exists($script_path)) {
        wp_enqueue_script(
            'reinar-marketing-site',
            $theme_uri . '/assets/site.js',
            [],
            (string) filemtime($script_path),
            true
        );
    }
}
add_action('wp_enqueue_scripts', 'reinar_marketing_enqueue_assets');

function reinar_marketing_body_classes(array $classes): array {
    $classes[] = 'reinar-marketing';
    return $classes;
}
add_filter('body_class', 'reinar_marketing_body_classes');

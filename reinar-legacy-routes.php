<?php
/**
 * Plugin Name: Reinar Legacy Routes
 * Description: Preserva rotas legadas com extensão .html durante a migração da Reinar Marketing para WordPress.
 * Version: 0.1.0
 * Requires at least: 6.4
 * Requires PHP: 8.1
 * Author: Reinar Marketing
 * Text Domain: reinar-legacy-routes
 */

declare(strict_types=1);

if (! defined('ABSPATH')) {
    exit;
}

const REINAR_LEGACY_QUERY_VAR = 'reinar_legacy_path';
const REINAR_LEGACY_PATH_META = '_reinar_legacy_path';
const REINAR_LANGUAGE_META = '_reinar_language';
const REINAR_TRANSLATION_GROUP_META = '_reinar_translation_group';
const REINAR_CANONICAL_META = '_reinar_canonical_url';
const REINAR_HREFLANG_META = '_reinar_hreflang_map';

function reinar_legacy_routes_register_rule(): void {
    add_rewrite_rule(
        '^(.+\\.html)/?$',
        'index.php?' . REINAR_LEGACY_QUERY_VAR . '=$matches[1]',
        'top'
    );
}
add_action('init', 'reinar_legacy_routes_register_rule');

function reinar_legacy_routes_query_vars(array $vars): array {
    $vars[] = REINAR_LEGACY_QUERY_VAR;
    return $vars;
}
add_filter('query_vars', 'reinar_legacy_routes_query_vars');

function reinar_legacy_routes_activate(): void {
    reinar_legacy_routes_register_rule();
    flush_rewrite_rules();
}
register_activation_hook(__FILE__, 'reinar_legacy_routes_activate');

function reinar_legacy_routes_deactivate(): void {
    flush_rewrite_rules();
}
register_deactivation_hook(__FILE__, 'reinar_legacy_routes_deactivate');

function reinar_legacy_routes_normalize(string $path): string {
    $path = '/' . ltrim(rawurldecode($path), '/');
    $path = preg_replace('#/+#', '/', $path) ?: '/';
    return untrailingslashit($path);
}

function reinar_legacy_routes_current_path(): string {
    $path = get_query_var(REINAR_LEGACY_QUERY_VAR);
    return is_string($path) ? reinar_legacy_routes_normalize($path) : '';
}

function reinar_legacy_routes_find_post(string $path): ?WP_Post {
    $posts = get_posts([
        'post_type'      => ['page', 'post'],
        'post_status'    => 'publish',
        'posts_per_page' => 1,
        'meta_key'       => REINAR_LEGACY_PATH_META,
        'meta_value'     => $path,
        'no_found_rows'  => true,
    ]);

    return $posts[0] ?? null;
}

function reinar_legacy_routes_load_main_query(WP_Query $query): void {
    if (is_admin() || ! $query->is_main_query()) {
        return;
    }

    $path = reinar_legacy_routes_current_path();
    if ($path === '') {
        return;
    }

    $post = reinar_legacy_routes_find_post($path);
    if (! $post) {
        $query->set_404();
        return;
    }

    $query->set('p', $post->ID);
    $query->set('post_type', $post->post_type);
    $query->set('name', '');
    $query->set('page_id', $post->post_type === 'page' ? $post->ID : 0);
}
add_action('pre_get_posts', 'reinar_legacy_routes_load_main_query');

function reinar_legacy_routes_disable_canonical_redirect(?string $redirect_url): ?string {
    return reinar_legacy_routes_current_path() !== '' ? null : $redirect_url;
}
add_filter('redirect_canonical', 'reinar_legacy_routes_disable_canonical_redirect');

function reinar_legacy_routes_current_post(): ?WP_Post {
    $post = get_post();
    return $post instanceof WP_Post ? $post : null;
}

function reinar_legacy_routes_canonical_url(): string {
    $post = reinar_legacy_routes_current_post();
    if (! $post) {
        return '';
    }

    $stored = get_post_meta($post->ID, REINAR_CANONICAL_META, true);
    if (is_string($stored) && filter_var($stored, FILTER_VALIDATE_URL)) {
        return esc_url_raw($stored);
    }

    $path = reinar_legacy_routes_current_path();
    return $path !== '' ? home_url($path) : get_permalink($post);
}

function reinar_legacy_routes_hreflang_map(): array {
    $post = reinar_legacy_routes_current_post();
    if (! $post) {
        return [];
    }

    $raw = get_post_meta($post->ID, REINAR_HREFLANG_META, true);
    if (is_array($raw)) {
        return $raw;
    }

    if (! is_string($raw) || $raw === '') {
        return [];
    }

    $map = json_decode($raw, true);
    return is_array($map) ? $map : [];
}

function reinar_legacy_routes_output_seo_links(): void {
    if (! apply_filters('reinar_legacy_routes_output_seo_links', true)) {
        return;
    }

    $canonical = reinar_legacy_routes_canonical_url();
    if ($canonical !== '') {
        printf("<link rel=\"canonical\" href=\"%s\">\n", esc_url($canonical));
    }

    foreach (reinar_legacy_routes_hreflang_map() as $language => $url) {
        if (! is_string($language) || ! is_string($url) || ! filter_var($url, FILTER_VALIDATE_URL)) {
            continue;
        }
        printf(
            "<link rel=\"alternate\" hreflang=\"%s\" href=\"%s\">\n",
            esc_attr($language),
            esc_url($url)
        );
    }
}
add_action('wp_head', 'reinar_legacy_routes_output_seo_links', 3);

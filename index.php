<?php
/**
 * Fallback inicial do tema Reinar Marketing.
 * A migração das páginas institucionais ocorre em templates específicos.
 */
get_header();
?>
<main id="primary" class="site-main">
    <?php if (have_posts()) : ?>
        <?php while (have_posts()) : the_post(); ?>
            <article <?php post_class(); ?>>
                <header class="entry-header">
                    <h1><?php the_title(); ?></h1>
                </header>
                <div class="entry-content">
                    <?php the_content(); ?>
                </div>
            </article>
        <?php endwhile; ?>
    <?php else : ?>
        <p><?php esc_html_e('O conteúdo desta página será migrado para o tema Reinar Marketing.', 'reinar-marketing'); ?></p>
    <?php endif; ?>
</main>
<?php
get_footer();

/* ==========================================================================
   Comercial CWC Ltda. — Interacciones Modernas (Vanilla JS)
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Header elevación al hacer scroll
    const header = document.querySelector('.site-header');
    if (header) {
        const toggleScrolled = () => {
            header.classList.toggle('scrolled', window.scrollY > 16);
        };
        toggleScrolled();
        window.addEventListener('scroll', toggleScrolled, { passive: true });
    }

    // 2. Menú móvil accesible
    const navToggle = document.querySelector('.nav-toggle');
    const navMenu = document.querySelector('.nav-menu');
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', () => {
            const isOpen = navMenu.classList.toggle('open');
            navToggle.setAttribute('aria-expanded', String(isOpen));
            const icon = navToggle.querySelector('i');
            if (icon) {
                icon.className = isOpen ? 'fas fa-times' : 'fas fa-bars';
            }
        });

        navMenu.querySelectorAll('a').forEach((link) => {
            link.addEventListener('click', () => {
                navMenu.classList.remove('open');
                navToggle.setAttribute('aria-expanded', 'false');
                const icon = navToggle.querySelector('i');
                if (icon) icon.className = 'fas fa-bars';
            });
        });
    }

    // 3. Auto-cierre de notificaciones Toast
    document.querySelectorAll('.toast').forEach((toast) => {
        const closeBtn = toast.querySelector('.toast-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => toast.remove());
        }
        setTimeout(() => {
            if (toast.isConnected) toast.remove();
        }, 5000);
    });

    // 4. Carrusel de líneas destacadas (con pausa en hover y soporte táctil)
    const track = document.querySelector('.showcase-track');
    if (track) {
        const slides = Array.from(track.querySelectorAll('.showcase-slide'));
        const dots = Array.from(document.querySelectorAll('.showcase-dot'));
        const prevBtn = document.querySelector('.showcase-arrow.prev');
        const nextBtn = document.querySelector('.showcase-arrow.next');
        const wrapper = document.querySelector('.showcase-wrapper');

        let index = 0;
        let timer = null;

        const goTo = (nextIndex) => {
            index = (nextIndex + slides.length) % slides.length;
            track.style.transform = `translateX(-${index * 100}%)`;
            dots.forEach((dot, i) => {
                dot.classList.toggle('active', i === index);
                dot.setAttribute('aria-selected', String(i === index));
            });
        };

        const startAuto = () => {
            stopAuto();
            timer = setInterval(() => goTo(index + 1), 5500);
        };

        const stopAuto = () => {
            if (timer) clearInterval(timer);
        };

        if (prevBtn) prevBtn.addEventListener('click', () => { goTo(index - 1); startAuto(); });
        if (nextBtn) nextBtn.addEventListener('click', () => { goTo(index + 1); startAuto(); });
        dots.forEach((dot, i) => {
            dot.addEventListener('click', () => { goTo(i); startAuto(); });
        });

        if (wrapper) {
            wrapper.addEventListener('mouseenter', stopAuto);
            wrapper.addEventListener('mouseleave', startAuto);

            let touchStartX = 0;
            wrapper.addEventListener('touchstart', (e) => {
                touchStartX = e.changedTouches[0].screenX;
            }, { passive: true });
            wrapper.addEventListener('touchend', (e) => {
                const delta = e.changedTouches[0].screenX - touchStartX;
                if (Math.abs(delta) > 45) {
                    goTo(delta < 0 ? index + 1 : index - 1);
                    startAuto();
                }
            }, { passive: true });
        }

        startAuto();
    }

    // 5. Lightbox nativo <dialog> para ver producto en grande y cotizar por WhatsApp
    const lightboxDialog = document.getElementById('productLightbox');
    if (lightboxDialog) {
        const lbImg = document.getElementById('lightboxImage');
        const lbTitle = document.getElementById('lightboxTitle');
        const lbCategory = document.getElementById('lightboxCategory');
        const lbWhatsapp = document.getElementById('lightboxWhatsapp');

        document.querySelectorAll('[data-lightbox-src]').forEach((trigger) => {
            trigger.addEventListener('click', () => {
                const src = trigger.getAttribute('data-lightbox-src');
                const title = trigger.getAttribute('data-lightbox-title') || 'Producto Comercial CWC';
                const cat = trigger.getAttribute('data-lightbox-cat') || 'Catálogo CWC';

                if (lbImg) {
                    lbImg.src = src;
                    lbImg.alt = title;
                }
                if (lbTitle) lbTitle.textContent = title;
                if (lbCategory) lbCategory.textContent = cat;
                if (lbWhatsapp) {
                    const msg = encodeURIComponent(`Hola Comercial CWC, me interesa cotizar el producto: ${title}`);
                    lbWhatsapp.href = `https://wa.me/56922418508?text=${msg}`;
                }
                lightboxDialog.showModal();
            });
        });

        lightboxDialog.addEventListener('click', (e) => {
            if (e.target === lightboxDialog) lightboxDialog.close();
        });
        lightboxDialog.querySelectorAll('[data-close-dialog]').forEach((btn) => {
            btn.addEventListener('click', () => lightboxDialog.close());
        });
    }

    // 6. Filtrado instantáneo en vivo (Catálogo y Gestión de Productos)
    const liveSearchInput = document.getElementById('liveProductSearch');
    const liveCategorySelect = document.getElementById('liveCategoryFilter');
    const filterableCards = Array.from(document.querySelectorAll('[data-product-card]'));
    const visibleCountEl = document.getElementById('visibleProductsCount');

    if ((liveSearchInput || liveCategorySelect) && filterableCards.length > 0) {
        const applyFilter = () => {
            const query = (liveSearchInput ? liveSearchInput.value : '').trim().toLowerCase();
            const catId = liveCategorySelect ? liveCategorySelect.value : '';
            let visible = 0;

            filterableCards.forEach((card) => {
                const name = (card.getAttribute('data-product-name') || '').toLowerCase();
                const catName = (card.getAttribute('data-product-cat-name') || '').toLowerCase();
                const cardCatId = card.getAttribute('data-product-cat-id') || '';

                const matchesQuery = !query || name.includes(query) || catName.includes(query);
                const matchesCat = !catId || cardCatId === catId;
                const show = matchesQuery && matchesCat;

                card.style.display = show ? '' : 'none';
                if (show) visible += 1;
            });

            if (visibleCountEl) {
                visibleCountEl.textContent = String(visible);
            }
        };

        if (liveSearchInput) liveSearchInput.addEventListener('input', applyFilter);
        if (liveCategorySelect) liveCategorySelect.addEventListener('change', applyFilter);
    }

    // 7. Modal de confirmación <dialog> para eliminar productos o categorías (POST seguro)
    const confirmDialog = document.getElementById('confirmDeleteDialog');
    if (confirmDialog) {
        const confirmForm = document.getElementById('confirmDeleteForm');
        const confirmItemName = document.getElementById('confirmDeleteName');

        document.querySelectorAll('[data-delete-url]').forEach((btn) => {
            btn.addEventListener('click', () => {
                const url = btn.getAttribute('data-delete-url');
                const name = btn.getAttribute('data-delete-name') || 'este elemento';
                if (confirmForm) confirmForm.setAttribute('action', url);
                if (confirmItemName) confirmItemName.textContent = name;
                confirmDialog.showModal();
            });
        });

        confirmDialog.addEventListener('click', (e) => {
            if (e.target === confirmDialog) confirmDialog.close();
        });
        confirmDialog.querySelectorAll('[data-close-dialog]').forEach((btn) => {
            btn.addEventListener('click', () => confirmDialog.close());
        });
    }

    // 8. Vista previa de imagen al subir o editar producto
    const fileInput = document.getElementById('id_imagen');
    const previewWrap = document.getElementById('imagePreviewWrap');
    const previewImg = document.getElementById('imagePreviewEl');
    const dropzone = document.getElementById('uploadDropzone');

    if (fileInput && previewWrap && previewImg) {
        fileInput.addEventListener('change', () => {
            const file = fileInput.files && fileInput.files[0];
            if (!file) return;
            const reader = new FileReader();
            reader.onload = (ev) => {
                previewImg.src = ev.target.result;
                previewWrap.hidden = false;
            };
            reader.readAsDataURL(file);
        });

        if (dropzone) {
            ['dragenter', 'dragover'].forEach((evt) => {
                dropzone.addEventListener(evt, () => dropzone.classList.add('dragover'));
            });
            ['dragleave', 'drop'].forEach((evt) => {
                dropzone.addEventListener(evt, () => dropzone.classList.remove('dragover'));
            });
        }
    }
});

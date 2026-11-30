document.addEventListener("DOMContentLoaded", () => {
    const zoomDialog = document.getElementById("image-zoom-dialog");
    const zoomImage = document.getElementById("image-zoom-target");
    const zoomViewport = document.getElementById("image-zoom-viewport");
    const zoomSlider = document.getElementById("image-zoom-level");
    const zoomValue = document.getElementById("image-zoom-value");

    let zoom = 1;
    let panX = 0;
    let panY = 0;

    const applyTransform = () => {
        zoomImage.style.transform =
            `translate(${panX}px, ${panY}px) scale(${zoom})`;
    };

    const clampPan = () => {
        const vw = zoomViewport.clientWidth;
        const vh = zoomViewport.clientHeight;

        const scaledW = zoomImage.offsetWidth * zoom;
        const scaledH = zoomImage.offsetHeight * zoom;

        const maxX = Math.max(0, (scaledW - vw) / 2);
        const maxY = Math.max(0, (scaledH - vh) / 2);

        panX = Math.min(maxX, Math.max(-maxX, panX));
        panY = Math.min(maxY, Math.max(-maxY, panY));
    };

    const setZoom = (value) => {
        zoom = Math.min(5, Math.max(1, value));

        if (zoom === 1) {
            panX = 0;
            panY = 0;
        }

        zoomSlider.value = zoom;
        zoomValue.value = `${Math.round(zoom * 100)}%`;

        clampPan();
        applyTransform();
    };

    if (zoomDialog && zoomImage && zoomSlider && zoomValue && zoomViewport) {
        document.querySelectorAll(".zoomable-image").forEach((image) => {
            const openViewer = () => {
                zoomImage.src = image.src;
                zoomImage.alt = image.alt;
                panX = 0;
                panY = 0;
                setZoom(1);
                zoomDialog.showModal();
            };

            image.addEventListener("click", openViewer);
            image.addEventListener("keydown", (event) => {
                if (event.key === "Enter" || event.key === " ") {
                    event.preventDefault();
                    openViewer();
                }
            });
        });

        document.getElementById("image-zoom-close").addEventListener("click", () => {
            zoomDialog.close();
        });

        document.getElementById("image-zoom-in").addEventListener("click", () => {
            setZoom(zoom + 0.25);
        });

        document.getElementById("image-zoom-out").addEventListener("click", () => {
            setZoom(zoom - 0.25);
        });

        document.getElementById("image-zoom-reset").addEventListener("click", () => {
            setZoom(1);
        });

        zoomSlider.addEventListener("input", () => {
            setZoom(Number(zoomSlider.value));
        });

        zoomViewport.addEventListener("wheel", (event) => {
            event.preventDefault();

            const rect = zoomViewport.getBoundingClientRect();
            const cx = event.clientX - rect.left - rect.width  / 2;
            const cy = event.clientY - rect.top  - rect.height / 2;

            const oldZoom = zoom;
            const newZoom = Math.min(5, Math.max(1, oldZoom + (event.deltaY < 0 ? 0.25 : -0.25)));
            const ratio = newZoom / oldZoom;

            panX = (panX - cx) * ratio + cx;
            panY = (panY - cy) * ratio + cy;

            setZoom(newZoom);
        }, { passive: false });


        let isDragging = false;
        let dragStartX = 0;
        let dragStartY = 0;

        zoomViewport.addEventListener("pointerdown", (event) => {
            if (event.button !== 0) return;
            if (zoom <= 1) return;

            isDragging = true;
            dragStartX = event.clientX - panX;
            dragStartY = event.clientY - panY;

            zoomViewport.setPointerCapture(event.pointerId);
            zoomViewport.classList.add("dragging");
            event.preventDefault();
        });

        zoomViewport.addEventListener("pointermove", (event) => {
            if (!isDragging) return;

            panX = event.clientX - dragStartX;
            panY = event.clientY - dragStartY;

            clampPan();
            applyTransform();
        });

        const endDrag = (event) => {
            if (!isDragging) return;
            isDragging = false;

            if (zoomViewport.hasPointerCapture(event.pointerId)) {
                zoomViewport.releasePointerCapture(event.pointerId);
            }
            zoomViewport.classList.remove("dragging");
        };

        zoomViewport.addEventListener("pointerup", endDrag);
        zoomViewport.addEventListener("pointercancel", endDrag);

        zoomDialog.addEventListener("click", (event) => {
            if (event.target === zoomDialog) {
                zoomDialog.close();
            }
        });

        zoomImage.addEventListener("load", () => {
            if (zoomDialog.open) {
                clampPan();
                applyTransform();
            }
        });

        if (typeof ResizeObserver !== "undefined") {
            new ResizeObserver(() => {
                if (!zoomDialog.open) return;
                clampPan();
                applyTransform();
            }).observe(zoomViewport);
        }
    }

    const toggleButton = document.getElementById("toggle-boxes");
    const imageViewers = document.querySelectorAll(".image-viewer");

    if (toggleButton && imageViewers.length) {
        toggleButton.addEventListener("click", () => {
            const visible =
                toggleButton.getAttribute("aria-pressed") !== "true";

            imageViewers.forEach((imageViewer) => {
                imageViewer.classList.toggle("show-boxes", visible);
            });

            toggleButton.setAttribute("aria-pressed", String(visible));
            toggleButton.textContent = visible
                ? "Hide bounding boxes"
                : "Show bounding boxes";
        });
    }

    const imageTabs = document.querySelectorAll(".image-tab");
    const imageLayout = document.querySelector(".image-layout");

    if (!imageLayout) {
        return;
    }

    imageTabs.forEach((tab) => {
        tab.addEventListener("click", () => {
            const layout = tab.dataset.layout;

            imageLayout.dataset.layout = layout;

            imageTabs.forEach((item) => {
                item.classList.toggle("active", item === tab);
            });
        });
    });
});
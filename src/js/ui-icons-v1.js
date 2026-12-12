(() => {
    const output = document.getElementById("copy-status");

    function copyButton(text, label, className = "") {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = label;
        button.className = className;
        button.addEventListener("click", async () => {
            try {
                await navigator.clipboard.writeText(text);
                output.textContent = "Copied";
            } catch {
                output.textContent = "Copy unavailable. Select and copy the text on the page.";
            }
        });
        return button;
    }

    document.querySelectorAll("pre").forEach(block => {
        block.after(copyButton(block.textContent.trimEnd(), "Copy example"));
    });

    const isCatalogue = window.location.pathname.endsWith("/ui-icons/");

    if (!isCatalogue) {
        document.querySelectorAll("tbody td:last-child a").forEach(link => {
            link.after(copyButton(link.href, "Copy URL", "copy-url"));
        });
    }

    if (isCatalogue) {
        const table = document.querySelector("table");
        const controls = document.createElement("div");
        controls.className = "search-controls";
        const label = document.createElement("label");
        label.textContent = "Find an icon";
        const search = document.createElement("input");
        search.id = "icon-search";
        search.type = "search";
        search.placeholder = "For example: requirements, clock, laptop";
        label.htmlFor = search.id;
        const count = document.createElement("output");
        count.setAttribute("aria-live", "polite");
        const rows = [...table.querySelectorAll("tbody tr")];
        const update = () => {
            const query = search.value.trim().toLowerCase();
            let shown = 0;
            rows.forEach(row => {
                row.hidden = !row.cells[1].textContent.toLowerCase().includes(query);
                if (!row.hidden) shown++;
            });
            count.textContent = `${shown} icons`;
        };
        search.addEventListener("input", update);
        controls.append(label, search, count);
        table.before(controls);
        update();
    }
})();

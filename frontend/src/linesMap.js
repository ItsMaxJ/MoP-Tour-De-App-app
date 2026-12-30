async function showLines(container, query) {
    const lines = await getLines();
    showLinesSite(container, lines, query === null ? "" : query);
    lineSearchInput.addEventListener("input", () => {
        showLinesSite(container, lines, lineSearchInput.value);
    });
}

const lineSearchInput = document.getElementById("line-search");
const lineViewSite = document.getElementById("line-site-view");
const linesListView = document.getElementById("lines-list-view");
const linesContainer = document.getElementById("line-list");

const params = new URLSearchParams(window.location.search);const lineId = Number(params.get("id"));
const searchText = params.get("search");params.delete("search");
const url = new URL(window.location.href);
url.search = params.toString();
window.history.replaceState({}, '', url);

(async () => {
    if (lineId) {
        lineViewSite.hidden = false;
        linesListView.hidden = true;
        showLineSite(lineViewSite, await getLine(lineId), await getStops());
    }
    else {
        lineViewSite.hidden = true;
        linesListView.hidden = false;
        await showLines(linesContainer, searchText);
    }
})();

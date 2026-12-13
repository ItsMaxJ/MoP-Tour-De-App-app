function showLinesSite(container, lines, query = "") {
    const searchTerms = query
        .split(",")
        .map(term => term.trim().toLocaleLowerCase())
        .filter(Boolean);

    const matchingLines = lines.filter(line =>
        searchTerms.length === 0 ||
        searchTerms.some(term =>
            line.name.toLocaleLowerCase().includes(term)
        )
    );

	container.replaceChildren();
	if (matchingLines.length === 0) {
		container.textContent = "No lines found";
		return;
	}

    for (const i in matchingLines) {
        const lineName = document.createElement("h2");
        const a = document.createElement("a");
        a.classList.add("mouse-hover");
        lineName.innerText = "Line " + matchingLines[i].name;
        a.appendChild(lineName);
        const infoList = ["number", "color", "type", "id", "routes"];
        for (const info in infoList) {
            const p = document.createElement("p");
            p.innerText = infoList[info] + ": " + matchingLines[i][infoList[info]];
            a.appendChild(p);
        }
        a.style.cursor = "pointer";
        
        a.addEventListener("click", async () => {
            const url = new URL(window.location.href);
            url.searchParams.set("id", matchingLines[i].id);
            window.location.href = url;
        });

        container.appendChild(a);
    }
}

function showLineSite(container, line, allStops) {
    container.replaceChildren();
    if (line === null) {
        container.textContent = "line not found";
        return;
    }
    const lineInfo = document.createElement("div");
    lineInfo.style.marginBottom = "10px";
    const lineName = document.createElement("h2");
    lineName.innerText = "Line " + line.name;
    lineInfo.appendChild(lineName);
    const infoList = ["number", "color", "type", "id", "routes"];
    for (const info in infoList) {
        const p = document.createElement("p");
        p.innerText = infoList[info] + ": " + line[infoList[info]];
        lineInfo.appendChild(p);
    }
    container.appendChild(lineInfo);

    const stopsList = document.createElement("div");
    stopsList.classList.add("stop-list");
    renderStopImages(stopsList, getStopsByLine(line.name, allStops));
    container.appendChild(stopsList);
}

function getStopsByLine(lineName, stops) {
    let choosenStops = [];
    for (const stop in stops) {
        if (stops[stop].lines.includes(lineName)) {
            choosenStops.push(stops[stop]);
        }
    }
    return choosenStops;
}
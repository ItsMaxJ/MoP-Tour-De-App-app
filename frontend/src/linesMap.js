async function showLines(container) {
    container.replaceChildren();
    const lines = await getLines();
    if (lines.length === 0) {
        const p = document.createElement("p");
        p.innerText = "no lines";
        container.appendChild(p);
        return;
    }

    for (const i in lines) {
        const lineDiv = document.createElement("div");
        const lineName = document.createElement("h2");
        lineName.innerText = "Line " + lines[i].name;
        lineDiv.appendChild(lineName);
        const infoList = ["color", "type"];
        for (const info in infoList) {
            const p = document.createElement("p");
            p.innerText = infoList[info] + ": " + lines[i][infoList[info]];
            lineDiv.appendChild(p);
        }
        container.appendChild(lineDiv);
    }
}

const linesContainer = document.getElementById("line-list");
showLines(linesContainer);
async function showLines(container) {
    const lines = await getLines();
    console.log(lines);
    if (lines.length === 0) {
        const p = document.createElement("p");
        p.innerText = "no lines";
        container.appendChild(p);
        return;
    }

    lines.forEach(line => {
        const lineDiv = document.createElement("div");
        line.forEach(text => {
            const p = document.createElement("p");
            lineDiv.appendChild(p);
        });
        container.appendChild(lineDiv);
    });
}

const linesContainer = document.getElementById("lines-box");
showLines(linesContainer);
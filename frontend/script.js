const questionInput =
    document.getElementById("question");

const generateButton =
    document.getElementById("generateButton");

const clearButton =
    document.getElementById("clearButton");

const copyButton =
    document.getElementById("copyButton");

const errorBox =
    document.getElementById("error");

const loadingBox =
    document.getElementById("loading");

const sqlSection =
    document.getElementById("sqlSection");

const resultsSection =
    document.getElementById("resultsSection");

const sqlOutput =
    document.getElementById("sql");

const resultsHead =
    document.getElementById("resultsHead");

const resultsBody =
    document.getElementById("resultsBody");


// =========================
// GENERATE SQL
// =========================

generateButton.addEventListener(
    "click",
    generateSQL
);


async function generateSQL() {

    const question =
        questionInput.value.trim();


    if (!question) {

        showError(
            "Please enter a question."
        );

        return;
    }


    // Reset UI
    hideError();

    sqlSection.classList.add("hidden");

    resultsSection.classList.add("hidden");

    resultsHead.innerHTML = "";

    resultsBody.innerHTML = "";


    // Loading state
    generateButton.disabled = true;

    clearButton.disabled = true;

    generateButton.textContent =
        "Generating...";

    loadingBox.classList.remove(
        "hidden"
    );


    try {

        const response = await fetch(
            `http://127.0.0.1:8000/ask?question=${encodeURIComponent(question)}`
        );


        const data =
            await response.json();


        console.log(
            "Backend response:",
            data
        );


        if (!response.ok) {

            showError(
                data.error ||
                "Backend returned an error."
            );

            return;
        }


        if (data.error) {

            showError(
                data.error
            );

            return;
        }


        // =========================
        // SQL
        // =========================

        sqlOutput.textContent =
            data.generated_sql || "";


        sqlSection.classList.remove(
            "hidden"
        );


        // =========================
        // RESULTS
        // =========================

        if (data.results) {

            displayResults(
                data.results.columns,
                data.results.rows
            );

        }

    }

    catch (error) {

        console.error(
            "Frontend error:",
            error
        );


        showError(
            "Unable to connect to the backend server. Make sure FastAPI is running."
        );

    }

    finally {

        loadingBox.classList.add(
            "hidden"
        );


        generateButton.disabled =
            false;

        clearButton.disabled =
            false;


        generateButton.textContent =
            "Generate SQL";

    }

}


// =========================
// DISPLAY RESULTS
// =========================

function displayResults(
    columns,
    rows
) {

    resultsHead.innerHTML = "";

    resultsBody.innerHTML = "";


    if (
        !rows ||
        rows.length === 0
    ) {

        const row =
            document.createElement("tr");


        const cell =
            document.createElement("td");


        cell.textContent =
            "No results found.";


        cell.colSpan =
            columns?.length || 1;


        row.appendChild(cell);

        resultsBody.appendChild(row);

        resultsSection.classList.remove(
            "hidden"
        );

        return;
    }


    // Headers

    const headerRow =
        document.createElement("tr");


    columns.forEach(column => {

        const th =
            document.createElement("th");


        th.textContent =
            column;


        headerRow.appendChild(th);

    });


    resultsHead.appendChild(
        headerRow
    );


    // Rows

    rows.forEach(rowData => {

        const row =
            document.createElement("tr");


        rowData.forEach(value => {

            const cell =
                document.createElement("td");


            cell.textContent =
                value === null
                    ? "NULL"
                    : value;


            row.appendChild(cell);

        });


        resultsBody.appendChild(row);

    });


    resultsSection.classList.remove(
        "hidden"
    );

}


// =========================
// COPY SQL
// =========================

copyButton.addEventListener(
    "click",
    async () => {

        const sql =
            sqlOutput.textContent;


        if (!sql) {
            return;
        }


        try {

            await navigator.clipboard.writeText(
                sql
            );


            copyButton.textContent =
                "Copied!";


            setTimeout(() => {

                copyButton.textContent =
                    "Copy SQL";

            }, 1500);

        }

        catch (error) {

            console.error(error);

        }

    }
);


// =========================
// CLEAR
// =========================

clearButton.addEventListener(
    "click",
    () => {

        questionInput.value = "";

        sqlOutput.textContent = "";

        resultsHead.innerHTML = "";

        resultsBody.innerHTML = "";

        sqlSection.classList.add(
            "hidden"
        );

        resultsSection.classList.add(
            "hidden"
        );

        hideError();

        questionInput.focus();

    }
);


// =========================
// ENTER SHORTCUT
// =========================

questionInput.addEventListener(
    "keydown",
    event => {

        if (
            event.key === "Enter" &&
            (event.ctrlKey || event.metaKey)
        ) {

            event.preventDefault();

            generateSQL();

        }

    }
);


// =========================
// ERROR
// =========================

function showError(message) {

    errorBox.textContent =
        message;

    errorBox.classList.remove(
        "hidden"
    );

}


function hideError() {

    errorBox.textContent = "";

    errorBox.classList.add(
        "hidden"
    );

}
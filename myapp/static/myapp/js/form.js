const form = document.getElementById("form");
const tableBody = document.getElementById("table-body");

form.addEventListener("submit", (e) => {
    e.preventDefault();
    const data = Object.fromEntries(
        new FormData(form).entries()
    );

    fetch("/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(data),
    })
    .then((response) => response.json())
    .then((data) => {
        tableBody.innerHTML =
        `
            <tr id="row-${data.id}" class="table-success">
                <th scope="row">${data.id}</th>
                <td>${data.title}</td>
                <td>${data.message}</td>
                <td>
                    <button
                        onclick="deletePost(${data.id})"
                        style="
                            background:red;
                            color:white;
                            border:none;
                            padding:5px 10px;
                            border-radius:5px;
                            cursor:pointer;
                        "
                    >
                        Delete
                    </button>
                </td>
            </tr>
        `
        + tableBody.innerHTML;
        form.reset();
    })
    .catch((error) => {
        console.error("Error:", error);
    });
});


function deletePost(id) {
    fetch(`/delete/${id}/`, {
        method: "DELETE"

    })
    .then((response) => response.json())
    .then((data) => {
        const row = document.getElementById(`row-${id}`);
        if (row) {
            row.remove();
        }
    })
    .catch((error) => {
        console.error("Error:", error);
    });
}
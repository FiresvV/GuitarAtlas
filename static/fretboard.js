function selectNote(note) {

    document.getElementById(
        "selected-note"
    ).innerText =
        `Selected Note: ${note}`;

    document
        .querySelectorAll(".note-circle")
        .forEach(circle => {

            circle.classList.remove(
                "highlight-note"
            );

        });

    document
        .querySelectorAll(
            `[data-note="${note}"]`
        )
        .forEach(circle => {

            circle.classList.add(
                "highlight-note"
            );

        });
}
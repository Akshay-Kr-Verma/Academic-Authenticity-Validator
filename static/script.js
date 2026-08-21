const fileInput =
    document.querySelector(
        'input[type="file"]'
    );

const fileName =
    document.getElementById(
        "file-name"
    );


if (fileInput) {

    fileInput.addEventListener(
        "change",
        function () {

            if (this.files.length > 0) {

                fileName.textContent =
                    "Selected: " +
                    this.files[0].name;

            } else {

                fileName.textContent = "";

            }

        }
    );

}
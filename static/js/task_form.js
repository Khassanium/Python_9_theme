const testMode = document.getElementById("id_test_mode");
const testCodeField = document.getElementById("test-code-field");

if (testMode && testCodeField) {
  const toggleTestCode = () => {
    testCodeField.hidden = testMode.value !== "unittest";
  };

  testMode.addEventListener("change", toggleTestCode);
  toggleTestCode();
}

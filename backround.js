chrome.commands.onCommand.addListener(async (command) => {
  if (command !== "run-console-command") return;

  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab?.id) return;

  chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => {
      const checkboxes = document.querySelectorAll('#pnlHistoricalReportDates input[type="checkbox"]');
      checkboxes.forEach(cb => {
        if (!cb.checked) cb.click();
      });
    }
  });
});

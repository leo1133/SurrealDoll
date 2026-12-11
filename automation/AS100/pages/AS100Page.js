import { as100Data } from "../data/as100Data.js";

/**
 * Page Object Model cho màn hình AS100 (Sales Analysis Dashboard) & Modal AS101
 * Tuân thủ Guardrail #9:
 * - Zero raw selectors inline (toàn bộ selector tĩnh lấy từ as100Data.selectors).
 * - Parameterized Locators cho các phần tử động (preset, KPI, cột bảng, store fee platform, modal row).
 * - Không chứa expect() trong POM.
 */
export class AS100Page {
  /**
   * @param {import('@playwright/test').Page} page
   */
  constructor(page) {
    this.page = page;
    const s = as100Data.selectors;
    const l = as100Data.labels;

    this.sidebar = page.locator(s.sidebar).first();
    this.breadcrumb = page.locator(s.breadcrumb).first();
    this.batchTimestamp = page.locator(s.batchTimestamp).first();

    this.userKeywordInput = page.locator(s.userKeywordInput).first();
    this.streamerKeywordInput = page.locator(s.streamerKeywordInput).first();
    this.startDateInput = page.locator(s.startDateInput).first();
    this.endDateInput = page.locator(s.endDateInput).first();

    this.categorySelect = page.locator(s.categorySelect).first();
    this.serviceSelect = page.locator(s.serviceSelect).first();
    this.streamTypeSelect = page.locator(s.streamTypeSelect).first();
    this.currencySelect = page.locator(s.currencySelect).first();

    this.searchButton = page.getByRole("button", { name: l.btnSearch, exact: true }).first();
    this.clearButton = page.getByRole("button", { name: l.btnClear, exact: true }).first();
    this.bulkStoreFeeButton = page.getByRole("button", { name: l.btnBulkStoreFee, exact: true });
    this.csvExportButton = page.getByRole("button", { name: l.btnCsvExport, exact: true });

    this.overallSection = page.locator(s.overallSection).first();
    this.periodSection = page.locator(s.periodSection).first();

    this.table = page.locator(s.dataTable).first();
    this.tableHeaders = this.table.locator(s.tableHeaders);
    this.tableRows = this.table.locator(s.tableRows);
    this.emptyState = page.locator(s.emptyState).or(page.getByText(as100Data.messages.CMMSG47)).first();
    this.pagination = page.locator(s.paginationContainer).first();

    // Modal AS101
    this.modalAs101 = page.locator(s.modalAs101).first();
    this.modalStartDateTime = page.locator(s.modalStartDateTime).first();
    this.modalEndDateTime = page.locator(s.modalEndDateTime).first();
    this.modalPlatformSelect = page.locator(s.modalPlatformSelect).first();
    this.modalTableRows = page.locator(s.modalTableRows);
    this.modalSelectAllCheckbox = page.locator(s.modalSelectAllCheckbox).first();
    this.modalRateInput = page.locator(s.modalRateInput).first();
    this.modalSearchButton = this.modalAs101.getByRole("button", { name: l.btnSearch, exact: true });
    this.modalClearButton = this.modalAs101.getByRole("button", { name: l.btnClear, exact: true });
    this.modalUpdateButton = this.modalAs101.getByRole("button", { name: l.btnUpdate, exact: true });
    this.modalCancelButton = this.modalAs101.getByRole("button", { name: l.btnCancel, exact: true });

    this.toastMessage = page.locator(s.toastMessage).first();
    this.errorAlert = page.locator(s.errorAlert).first();
  }

  // Parameterized Locators
  getPresetButton(presetLabel) {
    return this.page.getByRole("button", { name: presetLabel, exact: true });
  }

  getTableHeader(headerText) {
    return this.tableHeaders.filter({ hasText: headerText }).first();
  }

  getTableCell(rowIndex, columnName) {
    const colIdx = as100Data.selectors.columns[columnName];
    return this.tableRows.nth(rowIndex).locator(as100Data.selectors.tableCell).nth(colIdx);
  }

  getStoreFeeInput(platform) {
    return this.page.locator(`[data-testid="store-fee-input-${platform}"], input[name="store_fee_${platform}"]`).first();
  }

  getStoreFeeUpdateButton(platform) {
    return this.page.locator(`[data-testid="store-fee-submit-${platform}"]`).first();
  }

  getModalRowCheckbox(rowIndex) {
    return this.modalTableRows.nth(rowIndex).locator(as100Data.selectors.modalRowCheckbox).first();
  }

  getPageButton(pageNumber) {
    return this.pagination.getByRole("button", { name: String(pageNumber), exact: true });
  }

  // Navigation & Actions
  async goto(queryParams = {}) {
    const url = as100Data.routes.buildDashboardQuery(queryParams);
    await this.page.goto(url, {
      waitUntil: "domcontentloaded",
      timeout: as100Data.timeouts.pageLoad,
    });
  }

  async searchAndWaitResponse() {
    const responsePromise = this.page.waitForResponse(
      (res) => res.url().includes(as100Data.endpoints.dashboard) && res.request().method() === "GET",
      { timeout: as100Data.timeouts.apiResponse }
    );
    await this.searchButton.click();
    return responsePromise;
  }

  async clearFilters() {
    const responsePromise = this.page.waitForResponse(
      (res) => res.url().includes(as100Data.endpoints.dashboard) && res.request().method() === "GET",
      { timeout: as100Data.timeouts.apiResponse }
    );
    await this.clearButton.click();
    return responsePromise;
  }

  async openModalAs101() {
    const responsePromise = this.page.waitForResponse(
      (res) => res.url().includes(as100Data.endpoints.storeTransactions) && res.request().method() === "GET",
      { timeout: as100Data.timeouts.apiResponse }
    );
    await this.bulkStoreFeeButton.click();
    await this.modalAs101.waitFor({ state: "visible", timeout: as100Data.timeouts.pageLoad });
    return responsePromise;
  }

  async updateStoreFee(platform, rate) {
    const input = this.getStoreFeeInput(platform);
    await input.fill(String(rate));
    await this.getStoreFeeUpdateButton(platform).click();
  }
}

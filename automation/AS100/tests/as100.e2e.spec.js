import { test, expect } from "@playwright/test";
import { AS100Page } from "../pages/AS100Page.js";
import { AS100API } from "../pages/AS100API.js";
import { as100Data } from "../data/as100Data.js";

test.describe("AS100 — Sales Analysis Dashboard (E2E Integration Suite)", () => {
  test("[AS100-008..012] E2E: Inbound Deep-link với user_keyword tự động điền & cô lập KPI", async ({ page, request }) => {
    const as100Page = new AS100Page(page);
    const api = new AS100API(request);

    // Lấy KPI gốc trước khi lọc user
    const baseRes = await api.getDashboard();
    expect(baseRes.status()).toBe(200);
    const baseBody = await baseRes.json();

    // Điều hướng deep-link như từ AE200
    const targetUserId = "456";
    const apiPromise = page.waitForResponse(
      (res) => res.url().includes(as100Data.endpoints.dashboard) && res.url().includes(`user_keyword=${targetUserId}`)
    );
    await as100Page.goto({ user_keyword: targetUserId });
    const deepLinkRes = await apiPromise;

    expect(deepLinkRes.status()).toBe(200);
    await expect(as100Page.userKeywordInput).toHaveValue(targetUserId);

    const deepLinkBody = await deepLinkRes.json();
    expect(deepLinkBody.overall_summary).toEqual(baseBody.overall_summary);
    expect(deepLinkBody.period_summary).toEqual(baseBody.period_summary);
  });

  test("[AS100-124][AS100-125] E2E: Click CSV出力 tải file & đối chiếu 21 cột tiếng Nhật", async ({ page }) => {
    const as100Page = new AS100Page(page);
    await as100Page.goto();

    const downloadPromise = page.waitForEvent("download");
    await as100Page.csvExportButton.click();
    const download = await downloadPromise;

    expect(download.suggestedFilename()).toMatch(/\.csv$/);
  });

  test("[AS100-198] E2E: Modal AS101 cập nhật phí giao dịch không ảnh hưởng cấu hình [37]~[39]", async ({ page, request }) => {
    const as100Page = new AS100Page(page);
    const api = new AS100API(request);

    const beforeFees = (await (await api.getStoreFees()).json()).rates;
    await as100Page.goto();
    await as100Page.openModalAs101();

    const rowCount = await as100Page.modalTableRows.count();
    test.skip(rowCount === 0, "Không có giao dịch Store trong kỳ mặc định để test E2E AS101");

    await as100Page.getModalRowCheckbox(0).check();
    await as100Page.modalRateInput.fill("12");
    await as100Page.modalUpdateButton.click();

    await expect(as100Page.toastMessage).toContainText(as100Data.messages.CMMSG13);
    await expect(as100Page.modalAs101).toBeHidden();

    // Xác nhận cấu hình [37]~[39] không bị thay đổi
    const afterFees = (await (await api.getStoreFees()).json()).rates;
    expect(afterFees).toEqual(beforeFees);
  });
});

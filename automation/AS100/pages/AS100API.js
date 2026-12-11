import { as100Data } from "../data/as100Data.js";

/**
 * API Object Model cho 6 endpoints của màn hình AS100 & Modal AS101
 * Swagger: /docs#/Sales Dashboard
 */
export class AS100API {
  /**
   * @param {import('@playwright/test').APIRequestContext} request
   */
  constructor(request) {
    this.request = request;
  }

  /** API 1: GET /sales-dashboard */
  async getDashboard(params = {}, headers = {}) {
    return this.request.get(as100Data.endpoints.dashboard, { params, headers });
  }

  /** API 2: GET /sales-dashboard/store-fees */
  async getStoreFees(headers = {}) {
    return this.request.get(as100Data.endpoints.storeFees, { headers });
  }

  /** API 3: PUT /sales-dashboard/store-fees/{platform} */
  async updateStoreFee(platform, payload, headers = {}) {
    return this.request.put(as100Data.endpoints.storeFeeByPlatform(platform), {
      data: payload,
      headers,
    });
  }

  /** API 4: GET /sales-dashboard/store-transactions */
  async getStoreTransactions(params = {}, headers = {}) {
    return this.request.get(as100Data.endpoints.storeTransactions, { params, headers });
  }

  /** API 5: PUT /sales-dashboard/store-transactions/fees */
  async bulkUpdateStoreTransactionsFees(payload, headers = {}) {
    return this.request.put(as100Data.endpoints.bulkUpdateStoreFees, {
      data: payload,
      headers,
    });
  }

  /** API 6: GET /sales-dashboard/export.csv */
  async exportCsv(params = {}, headers = {}) {
    return this.request.get(as100Data.endpoints.exportCsv, { params, headers });
  }
}

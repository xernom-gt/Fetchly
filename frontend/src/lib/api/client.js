// Fetchly API Client

// Determine base URL dynamically
// Supports development default, environment variable fallback, and relative path for unified hosts
const rawBase = import.meta.env.VITE_API_BASE_URL || 
  (import.meta.env.DEV ? 'http://127.0.0.1:8000' : '');
const API_BASE = rawBase.replace(/\/+$/, '');

/**
 * Sends a POST request to extract metadata and direct video URLs.
 * @param {string} url The video URL to extract info from
 * @returns {Promise<import('../../app/models/schemas').ExtractResponse>}
 */
export async function extractVideo(url) {
  try {
    const response = await fetch(`${API_BASE}/api/extract`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ url }),
    });

    const data = await response.json();

    if (!response.ok) {
      // Return custom structured error format
      throw {
        status: response.status,
        error: data.error || 'Server Error',
        detail: data.detail || 'Failed to complete video extraction.'
      };
    }

    return data;
  } catch (err) {
    if (err.status) {
      throw err;
    }
    // Network/Connectivity failure
    throw {
      status: 500,
      error: 'Network Error',
      detail: 'Cannot connect to the Fetchly backend server.'
    };
  }
}

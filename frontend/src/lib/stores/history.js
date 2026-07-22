import { writable } from 'svelte/store';

// Retrieve initial history from localStorage safely
const isBrowser = typeof window !== 'undefined';
const initialData = isBrowser 
  ? JSON.parse(localStorage.getItem('fetchly_history') || '[]') 
  : [];

// Writable Svelte store
export const history = writable(initialData);

// Subscribe to store updates to persist in localStorage
if (isBrowser) {
  history.subscribe((value) => {
    localStorage.setItem('fetchly_history', JSON.stringify(value));
  });
}

/**
 * Adds an item to the download history.
 * Keeps only the 20 most recent entries.
 * @param {Object} video Video metadata (id, title, thumbnail, platform, author)
 * @param {string} quality Selected download resolution quality (e.g., '720p')
 */
export function addToHistory(video, quality) {
  history.update((items) => {
    // Remove exact match if it exists to push it to the top
    const filtered = items.filter(
      (item) => !(item.id === video.id && item.quality === quality)
    );

    const newItem = {
      id: video.id,
      title: video.title,
      thumbnail: video.thumbnail,
      platform: video.platform,
      author: video.author || 'Unknown',
      quality: quality,
      timestamp: Date.now(),
    };

    // Prepend and slice to top 20
    return [newItem, ...filtered].slice(0, 20);
  });
}

/**
 * Removes a specific item from the download history.
 * @param {string} id Video ID
 * @param {string} quality Resolution quality
 */
export function removeFromHistory(id, quality) {
  history.update((items) => 
    items.filter((item) => !(item.id === id && item.quality === quality))
  );
}

/**
 * Clears all items in the history.
 */
export function clearHistory() {
  history.set([]);
}

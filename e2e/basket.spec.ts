import { test, expect } from '@playwright/test';

test.describe('Basket', () => {
  test('adding an item updates the count', { tag: '@smoke' }, async ({ page }) => {
    await page.goto('/');
    await page.getByRole('button', { name: 'Add to basket' }).first().click();
    await expect(page.locator('#count')).toHaveText('1');
  });

  test('sold out items cannot be added', async ({ page }) => {
    await page.goto('/');
    await expect(page.getByRole('button', { name: 'Sold out' })).toBeDisabled();
  });
});

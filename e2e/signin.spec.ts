import { test, expect } from '@playwright/test';

test.describe('Sign in', () => {
  test('valid user signs in', { tag: '@smoke' }, async ({ page }) => {
    await page.goto('/');
    await page.getByLabel('Email').fill('ada@example.com');
    await page.getByLabel('Password').fill('correct-horse');
    await page.getByRole('button', { name: 'Sign in' }).click();
    await expect(page.getByRole('status')).toHaveText('Welcome back, Ada');
  });

  test('wrong password shows an error', async ({ page }) => {
    await page.goto('/');
    await page.getByLabel('Email').fill('ada@example.com');
    await page.getByLabel('Password').fill('nope');
    await page.getByRole('button', { name: 'Sign in' }).click();
    await expect(page.getByRole('status')).toHaveText('Wrong email or password');
  });
});

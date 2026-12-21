import { defineConfig, devices } from '@playwright/test';

// Windows installs Python as `python`; macOS and Linux often only have `python3`.
const python = process.platform === 'win32' ? 'python' : 'python3';

export default defineConfig({
  testDir: './e2e',
  reporter: [['list'], ['junit', { outputFile: 'reports/ui/results.xml' }]],
  use: { baseURL: 'http://localhost:4173' },
  // Serves the pretend shop in site/. A real suite would point at an environment.
  webServer: {
    command: `${python} -m http.server 4173 --directory site`,
    url: 'http://localhost:4173',
    reuseExistingServer: true,
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
  ],
});

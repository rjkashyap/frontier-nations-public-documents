// Q1719 config-only evaluation. Tina does not support complete HTML documents
// as collection formats, so this narrow Markdown demo targets README.md only.
// It cannot change a rendered training page heading without a separately approved
// content-model and rendering change. No admin build or cloud connection is active.
import { defineConfig } from 'tinacms';

export default defineConfig({
  branch: 'tdot/q1719-tinacms-config',
  clientId: process.env.NEXT_PUBLIC_TINA_CLIENT_ID,
  token: process.env.TINA_TOKEN,
  build: {
    publicFolder: 'site',
    outputFolder: 'admin',
  },
  schema: {
    collections: [
      {
        name: 'demo',
        label: 'Non-serving README heading demo (not a training page)',
        path: '.',
        format: 'md',
        match: { include: 'README' },
        ui: {
          allowedActions: { create: false, delete: false },
        },
        fields: [
          { name: 'body', label: 'README body', type: 'rich-text', isBody: true },
        ],
      },
    ],
  },
});

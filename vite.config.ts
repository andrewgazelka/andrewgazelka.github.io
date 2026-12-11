import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';
import { paperPreprocess } from './src/lib/paper-preprocess.ts';

export default defineConfig({
  plugins: [
    sveltekit({
      adapter: adapter({ fallback: '404.html' }),
      preprocess: [paperPreprocess()],
      prerender: { handleHttpError: 'fail' }
    })
  ]
});

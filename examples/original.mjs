// Draws one column (four measures) of a PJSK .sus with the SUS renderer of
// https://github.com/watagashi-uni/Uni-PJSK-Viewer-Frontend, which has to be
// checked out with its node_modules. Only pictures.py calls this.
//
//   node original.mjs VIEWER chart.sus out.png COLUMN PIXELS_A_SECOND SCALE
import { createRequire } from 'node:module'
import { readFileSync } from 'node:fs'
import path from 'node:path'

const [viewer, sus, out, column, height, scale] = process.argv.slice(2)
const need = createRequire(path.resolve(viewer, 'package.json'))
const vendor = path.resolve(viewer, 'src/vendor/sekai-sus2img')
const { outputFiles: [bundle] } = await need('esbuild').build({
  stdin: { contents: `export { parseSusText } from './parser'; export { renderScoreToSvg } from './renderer'`, resolveDir: vendor, loader: 'ts' },
  alias: { '@': path.resolve(viewer, 'src') }, bundle: true, write: false, format: 'esm', platform: 'neutral', logLevel: 'error',
})
const { parseSusText, renderScoreToSvg } = await import(`data:text/javascript;base64,${Buffer.from(bundle.contents).toString('base64')}`)
const { svg } = renderScoreToSvg(parseSusText(readFileSync(sus, 'utf8')), { noteHost: 'notes', noteSize: 18, timeHeight: Number(height) })
const notes = path.resolve(viewer, 'public/static/notes_new/custom01')
const inline = svg.replace(/^<\?xml.*?\?>/, '').replace(/href="notes\/([\w-]+\.png)"/g, (_, name) => `href="data:image/png;base64,${readFileSync(path.join(notes, name)).toString('base64')}"`)

const browser = await need('playwright').chromium.launch({ executablePath: process.env.CHROMIUM_PATH })
try {
  const page = await browser.newPage({ deviceScaleFactor: Number(scale) })
  await page.setContent(`<style>body { margin: 0 }</style>${inline}`)
  // Each column is an <svg> of its own in the picture: that one, alone.
  const size = await page.evaluate(k => {
    const whole = document.querySelector('svg'), columns = [...whole.children].filter(node => node.localName === 'svg'), one = columns[k]
    for (const node of [...whole.children]) if (node !== one && node.localName !== 'defs' && !node.matches('.background')) node.remove()
    const width = one.getAttribute('width'), height = one.getAttribute('height')
    one.setAttribute('x', 0); one.setAttribute('y', 0)
    whole.setAttribute('width', width); whole.setAttribute('height', height); whole.setAttribute('viewBox', `0 0 ${width} ${height}`)
    whole.style.display = 'block'
    return { width: Math.ceil(width), height: Math.ceil(height) }
  }, Number(column))
  await page.setViewportSize(size)
  await page.screenshot({ path: out, clip: { x: 0, y: 0, ...size } })
  console.log(JSON.stringify(size))
} finally { await browser.close() }

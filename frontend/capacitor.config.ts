// frontend/capacitor.config.ts
import { CapacitorConfig } from '@capacitor/cli'

const config: CapacitorConfig = {
  appId: 'com.scubashop.pos',
  appName: 'ScubaShop POS',
  webDir: 'dist',
  bundledWebRuntime: false
}

export default config
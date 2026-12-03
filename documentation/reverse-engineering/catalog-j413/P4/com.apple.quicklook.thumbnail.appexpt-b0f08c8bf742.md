# com.apple.quicklook.thumbnail.appexpt

Priority **P4** · Apple runtime, app components and alternatives without J413 evidence.

Family **macos-runtime**. This is a research ranking for J413, not proof of a device binding.

Measured on `Mac14,2`, macOS build `26C5056a`.

## Local evidence

- Path: `/System/Library/ExtensionKit/ExtensionPoints/com.apple.quicklook.thumbnail.appexpt`.
- Component kind: `appexpt`.
- Bundle identifier: `unavailable`.
- Version: `unavailable`.
- Declared executable: `unavailable`.
- Loaded kernel ID: unknown / not applicable.
- Kernel fileset entry: unknown / not applicable.

## Dependencies and matching

No kernel dependency listed in the collected metadata.

`extension_points`

```json
{
  "com.apple.quicklook.thumbnail": {
    "EXConnectionHandlerClass": "QLThumbnailConnectionHandler",
    "EXExtensionPointIsPublic": true,
    "EXSupportedPlatforms": [
      "macOS",
      "iOS",
      "xrOS",
      "macCatalyst"
    ]
  },
  "com.apple.quicklook.thumbnail.highmemory": {
    "EXConnectionHandlerClass": "QLThumbnailConnectionHandler",
    "EXExtensionPointIsPublic": false,
    "EXSupportedPlatforms": [
      "macOS",
      "iOS",
      "xrOS",
      "macCatalyst"
    ]
  },
  "com.apple.quicklook.thumbnail.secure": {
    "EXConnectionHandlerClass": "QLThumbnailConnectionHandler",
    "EXExtensionPointIsPublic": false,
    "EXSupportedPlatforms": [
      "macOS",
      "iOS",
      "xrOS",
      "macCatalyst"
    ]
  }
}
```

## Windows boundary

This is an Apple runtime or extension host component. Any equivalent Windows feature belongs to its corresponding Windows API or service.

The manifest exposes dependencies and matching rules. Internal control flow, firmware messages,
register semantics and Windows runtime behavior require separate evidence.
An observed IOKit class name is a correlation and may match several bundles.

[Platform research and source references](../PLATFORM.md)

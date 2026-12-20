# ADR 0002: TypeScript compatibility

Status: accepted
Date: 2026-12-20

## Context

The latest TypeScript release, 7.1.2, is outside the supported peer range of typescript-eslint 8.76.0. The M0 checks need both type checking and TypeScript linting.

## Options considered

- Use TypeScript 7.1.2: current, but outside the lint tool's supported range.
- Use TypeScript 6.0.3: supported by the lint tool, but not the latest TypeScript release.

## Decision

Use TypeScript 6.0.3, the latest stable 6.0 release, and keep the dependency pinned.

## Consequences

The dependency tree has a supported combination. We defer TypeScript 7 features until the lint tool supports them.

## Revisit when

typescript-eslint supports TypeScript 7 and the project checks pass with it.

## Evidence

`pnpm peers check` reported that typescript-eslint 8.76.0 supports TypeScript >=4.8.4 and <6.1.0. The [TypeScript package registry](https://www.npmjs.com/package/typescript) lists the releases.

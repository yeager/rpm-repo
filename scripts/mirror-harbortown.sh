#!/usr/bin/env bash
# Mirror the newest stable game package, including packaging-only revisions.
set -euo pipefail
format=${1:?pass deb or rpm}
output=${2:?pass a scratch directory}
repo=${GITHUB_REPOSITORY:?}
source=yeager/harbortownrollabout
case "$repo:$format" in
  yeager/debian-repo:deb|yeager/rpm-repo:rpm) ;;
  *) exit 2 ;;
esac
latest=$(gh api --paginate "repos/$source/releases" | jq -ser --arg format "$format" '
  add
  | map(select(.draft == false and .prerelease == false)
      | . as $release
      | (.tag_name | capture("^v(?<major>[0-9]+)\\.(?<minor>[0-9]+)\\.(?<patch>[0-9]+)(-binaries\\.(?<revision>[0-9]+))?$")) as $v
      | .assets[]
      | select(.name | test("^harbortown-[0-9][A-Za-z0-9.+~_-]*\\." + $format + "$"))
      | select(.digest | type == "string")
      | {tag: $release.tag_name, name, digest, order: [$v.major, $v.minor, $v.patch, ($v.revision // "0")] | map(tonumber)})
  | sort_by(.order) | last // error("No published Harbor Town package")
  | [.tag, .name, .digest] | @tsv')
IFS=$'\t' read -r tag name digest <<< "$latest"
[[ $digest =~ ^sha256:[0-9a-f]{64}$ ]]
mirror="harbortownrollabout-$tag"
mkdir -p "$output"
if ! gh release view "$mirror" -R "$repo" >/dev/null 2>&1; then
  gh release create "$mirror" -R "$repo" --draft --latest=false \
    --title "Harbor Town Rollabout $tag" --notes "Package from https://github.com/$source/releases/tag/$tag" >&2
fi
api_url=$(gh release view "$mirror" -R "$repo" --json apiUrl --jq .apiUrl)
mirror_digest() {
  gh api "$api_url" | jq -r --arg name "$name" '.assets[] | select(.name == $name) | .digest'
}
if [[ $(mirror_digest) != "$digest" ]]; then
  gh release download "$tag" -R "$source" --pattern "$name" --dir "$output"
  printf '%s  %s\n' "${digest#sha256:}" "$output/$name" | sha256sum --check >&2
  gh release upload "$mirror" -R "$repo" "$output/$name" --clobber >&2
  test "$(mirror_digest)" = "$digest"
fi
if [[ $(gh release view "$mirror" -R "$repo" --json isDraft --jq .isDraft) == true ]]; then
  gh release edit "$mirror" -R "$repo" --draft=false --latest=false >&2
fi
if [[ ! -f $output/$name ]]; then
  gh release download "$mirror" -R "$repo" --pattern "$name" --dir "$output"
fi
printf '%s  %s\n' "${digest#sha256:}" "$output/$name" | sha256sum --check >&2
printf '%s\t%s\t%s\n' "$name" "${digest#sha256:}" "https://github.com/$repo/releases/download/$mirror"

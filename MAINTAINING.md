# Maintaining this repository

Ash's own notes. Visitors want the [README](README.md).

Kodi downloads straight from the `master` branch, so anything pushed there is live at once, and `master` must keep its name.

## Which branches Kodi 20 and 21 follow

`git submodule update --remote` follows the branches named in `.gitmodules`:

| Folder | Copacetic | Copacetic Helper |
| --- | --- | --- |
| `nexus` (Kodi 20) | `nexus` | `nexus` |
| `omega` (Kodi 21) | `2.x` | `nexus` |

Never point these at `main` in either repository: that is helper 2.0 and Copacetic 3.0, for Kodi 22 only.

## Pushing an update (Kodi 22)

The `piers` folder has no submodules. It takes ready-made zips, because Copacetic 2 and Copacetic 3.0 hold built files that git doesn't. Raise the add-on's version number first, or nobody's Kodi will fetch it.

1. `python3 _add_zips.py piers path/to/first.zip path/to/second.zip` (this replaces each add-on's older zips and rewrites `addons.xml` and its md5)
2. `git status` to check
3. `git add .`
4. `git commit -m "commit comment"`
5. `git push origin`

## Pushing an update (Kodi 20 and 21)

0. To add a new addon, open terminal in repo folder: git submodule add https://github.com/realcopacetic/xyz
1. Update the addon and bump the addon version number
2. git submodule update --remote
3. python3 _repo_generator.py
3a. Manually delete older zip files now if needed
3b. git maintenance start / run
4. git diff / ls / git status to check
5. git add .
6. git commit -m "commit comment"
7. git push origin

## Troubleshooting

If you clone repo with submodules on a new machine and get an error when updating submodules, check .gitmodules. script.copacetic.helper may need branch = main for it to know there is not a master branch. (Older advice: use `nexus` now, as above.)

## The install page

`index.html` is what people see in Kodi under *Install from zip file*. Its link needs something after it (Kodi skips it otherwise), so keep the lines below it. After changing it, look at it in Kodi before telling anyone.

## Useful git commands

1. git submodule update --init --recursive --remote
** change the branch in .gitmodules then run this to update the branches used for submodules
Then do normal submodule update

2. git checkout --orphan new_branch_name
** create a new branch without commit history (then do normal add ., commit, push origin to new repo name)

3. git pull origin master --allow-unrelated-histories
After doing 1, you need to do this to allow a pull request to be merged back to master, will need to manually resolve conflicts

## Repository add-on changelog

**1.3**
- New icon and fanart, in the style of Copacetic 2's and the helper's. The install page and steps name it; the 1.2 zip stays in the repo because older links point to it

**1.2**
- Kodi 22 gets its own folder, `piers`

**1.1**
- Omega repo added

**1.0**
- Initial release

## Setting up a repository like this

The tutorial that used to fill the README is drinfernoo's, and lives with [the template](https://github.com/drinfernoo/repository.example). The copy that was here is in [the old README](https://github.com/realcopacetic/realcopacetic.github.io/blob/02d98f0/README.md).

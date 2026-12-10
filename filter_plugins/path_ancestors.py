from ansible.errors import AnsibleFilterError
import os


def path_ancestors(paths, stop_at=None):
    if isinstance(paths, str):
        paths = [paths]

    if stop_at is not None:
        if not isinstance(stop_at, str) or not stop_at.startswith("/"):
            raise AnsibleFilterError("stop_at must be an absolute path")
        stop_at = os.path.normpath(stop_at)

    result = []
    seen = set()

    for path in paths:
        if not isinstance(path, str) or not path.startswith("/"):
            raise AnsibleFilterError(
                f"path_ancestors expects absolute paths; got {path!r}"
            )

        path = os.path.normpath(path)

        if stop_at and os.path.commonpath([path, stop_at]) != stop_at:
            raise AnsibleFilterError(
                f"{path!r} is not inside stop_at {stop_at!r}"
            )

        current = os.path.dirname(path)

        while current not in ("", "/", stop_at):
            if current not in seen:
                result.append(current)
                seen.add(current)
            current = os.path.dirname(current)

    return result


class FilterModule:
    def filters(self):
        return {"path_ancestors": path_ancestors}

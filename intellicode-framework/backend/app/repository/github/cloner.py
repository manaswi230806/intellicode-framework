"""GitHub repository cloning logic"""
import os, shutil, uuid
import git
from app.core.config import settings
from app.utils.logger import logger


class GitHubCloner:

    @staticmethod
    def clone(url: str) -> str:
        """Clone a GitHub repo and return the local path."""
        dest = os.path.join(settings.UPLOAD_DIR, "repos", uuid.uuid4().hex)
        os.makedirs(dest, exist_ok=True)

        clone_url = url.rstrip("/")
        if not clone_url.endswith(".git"):
            clone_url += ".git"

        env = {}
        if settings.GITHUB_TOKEN:
            # Inject token into URL for private repos
            parts = clone_url.split("https://")
            clone_url = f"https://{settings.GITHUB_TOKEN}@{parts[1]}"

        logger.info(f"Cloning {url} → {dest}")
        try:
            git.Repo.clone_from(clone_url, dest, depth=1, env=env or None)
        except git.exc.GitCommandError as e:
            shutil.rmtree(dest, ignore_errors=True)
            raise RuntimeError(f"Failed to clone repository: {e}")

        logger.info(f"Clone complete: {dest}")
        return dest

"""QA-only GUI controls using the exact audited Apple Silicon candidate."""
import os
import pathlib
import re
import subprocess as sp
import tempfile
import time

APP_HASH = "913983975e1d922a7560c728480441d5765421a18f91b16e787bfd0af33bc56f"
STOCK_HASH = "1fc6da0f57cfa721ec053ab1e62ac1e9f256bd918281863e489b784e2f10beef"
ARTIFACT = "https://output.circle-artifacts.com/output/job/342da306-9344-4589-9c6c-f5e31b8fc5b9/artifacts/0/weldcome-candidate/Weldcome-1.0.3-macOS-Apple-Silicon-add-on.zip"
STOCK = "https://github.com/weldereffects/welder/releases/download/v0.3.2/welder-0.3.2-macos-arm64.zip"
SWIFT = r"""
import AppKit
import CoreGraphics
import Foundation

let wanted = URL(fileURLWithPath: CommandLine.arguments[1]).resolvingSymlinksInPath().path
let wait = Double(CommandLine.arguments[2]) ?? 30
let cleanup = CommandLine.arguments.dropFirst(3).first == "stop"
let stopAt = Date().addingTimeInterval(wait)
var foundProcess = false
var guiList = false
var visible = false
var matched = Set<pid_t>()

func apps() -> [NSRunningApplication] {
    NSWorkspace.shared.runningApplications.filter {
        $0.executableURL?.resolvingSymlinksInPath().path == wanted && !$0.isTerminated
    }
}

repeat {
    let running = apps()
    matched.formUnion(running.map { $0.processIdentifier })
    foundProcess = foundProcess || !running.isEmpty
    if let windows = CGWindowListCopyWindowInfo([.optionOnScreenOnly, .excludeDesktopElements], kCGNullWindowID) as? [[String: Any]] {
        guiList = true
        for w in windows {
            guard let owner = w[kCGWindowOwnerPID as String] as? NSNumber,
                  let layer = w[kCGWindowLayer as String] as? NSNumber,
                  let bounds = w[kCGWindowBounds as String] as? [String: NSNumber],
                  let width = bounds["Width"], let height = bounds["Height"] else { continue }
            if matched.contains(owner.int32Value) && layer.intValue == 0 &&
                  width.intValue >= 160 && height.intValue >= 100 {
                visible = true
            }
        }
    }
    if visible { break }
    Thread.sleep(forTimeInterval: 0.25)
} while Date() < stopAt

let live = apps()
print("gui_list=\(guiList) matched_process=\(foundProcess) live=\(!live.isEmpty) visible_window=\(visible)")
if cleanup { live.forEach { _ = $0.terminate() } }
"""

def run(args, timeout=30, check=True, **kwargs):
    return sp.run([str(x) for x in args], timeout=timeout, check=check, text=True, **kwargs)

def fetch(url, digest, path):
    import hashlib
    run(["curl", "-fLSs", "--proto", "=https", "--proto-redir", "=https", "--retry", "1",
         "--max-time", "65", "--max-filesize", "300000000", "--output", path, url], timeout=80)
    assert hashlib.file_digest(path.open("rb"), "sha256").hexdigest() == digest
    target = path.with_suffix("")
    run(["/usr/bin/ditto", "-x", "-k", "--norsrc", "--noextattr", path, target])
    return target

def result(args, env=None):
    return run(args, timeout=35, check=False, capture_output=True, env=env)

def report_stderr(data):
    data = re.sub(r"/(?:Users|private/tmp|var/folders|private/var/folders)/[^\s'\"]+", "[path]", data)
    if data.strip():
        print("stderr:", data[-1200:], flush=True)

with tempfile.TemporaryDirectory(prefix="weldcome-launch-control-") as work:
    area = pathlib.Path(work).resolve()
    print("macOS:", result(["/usr/bin/sw_vers", "-productVersion"]).stdout.strip(), flush=True)
    candidate = fetch(ARTIFACT, APP_HASH, area/"candidate.zip")/"Weldcome-1.0.3-Mac-arm64-add-on"
    stock = fetch(STOCK, STOCK_HASH, area/"stock.zip")/"welder-0.3.2-macos-arm64/Welder.app"
    manager = candidate/"manager"
    bundle = candidate/"Weldcome.app"
    run(["/usr/bin/codesign","--verify","--deep","--strict",stock])
    run(["/usr/bin/codesign","--verify","--deep","--strict",bundle])
    swift,probe=area/"probe.swift",area/"probe"
    swift.write_text(SWIFT)
    run(["/usr/bin/xcrun","swiftc",swift,"-o",probe],timeout=45)
    doc = area/"blank.txt"
    doc.write_text("Weldcome CI window control.\n")
    root = area/"independent home"
    cmd = ["python3","-B",manager/"manage.py","--root",root]
    release = run(cmd+["install",bundle,"--seal",(manager/"candidate.sha256").read_text().strip(),
              "--host",stock,"--allow-untested","--components","skin","familiar"],
              timeout=100,capture_output=True).stdout.strip()
    assert re.fullmatch(r"[a-zA-Z0-9._-]{3,160}",release)
    candidate_path = root/"Managed-Host"/release/"Weldcome.app"
    stock_exe = result(["/usr/libexec/PlistBuddy","-c","Print CFBundleExecutable",stock/"Contents/Info.plist"]).stdout.strip()
    assert re.fullmatch(r"[A-Za-z0-9_.-]+",stock_exe)
    cases = [
      ("TextEdit",pathlib.Path("/System/Applications/TextEdit.app/Contents/MacOS/TextEdit"),
       ["/usr/bin/open","-n","-a","/System/Applications/TextEdit.app",doc],18),
      ("Stock Welder",stock/"Contents/MacOS"/stock_exe,
       ["/usr/bin/open","-n","-a",stock],30),
      ("Installed Weldcome",candidate_path/"Contents/MacOS/welder_ui",cmd+["launch"],40),
    ]
    outputs={}
    for label,binary,launch,seconds in cases:
        assert binary.is_file(), label
        observer=sp.Popen([str(probe),str(binary),str(seconds),"stop"],stdout=sp.PIPE,text=True)
        try:
            status=result(launch)
            line=observer.communicate(timeout=seconds+5)[0].strip()
        finally:
            if observer.poll() is None: observer.kill(); observer.wait()
        outputs[label]=line
        print(label,"launch_rc=",status.returncode,line,flush=True)
        report_stderr(status.stderr)
    if "visible_window=true" not in outputs["Installed Weldcome"]:
        env=dict(os.environ, HOME=str(root/"Profile"), WELDCOME_ROOT=str(root),
                 WELDCOME_RELEASE="v783",WELDCOME_HOST_FONTS=str(stock/"Contents/Resources/fonts"),
                 WELDCOME_CORRIDOR_ENABLED="0",WELDCOME_MANAGER=str(manager/"manage.py"),
                 STRATA_GIZMO_PATH=str(candidate_path.parent/"familiar"))
        # Diagnostic only, never a replacement for the official LaunchServices test.
        try:
            debug=run([candidate_path/"Contents/MacOS/welder_ui","--nuke17","--size","1280x800",
                       "--screenshot",area/"stderr-probe.png"],timeout=25,check=False,capture_output=True,env=env)
            print("Direct diagnostic rc=",debug.returncode,"PNG=",(area/"stderr-probe.png").is_file(),flush=True)
            report_stderr(debug.stderr)
        except sp.TimeoutExpired as e:
            print("Direct diagnostic timed out",flush=True)
            report_stderr((e.stderr or b"").decode("utf-8","replace") if isinstance(e.stderr,bytes) else (e.stderr or ""))
    print("PROBE ONLY: this does not stamp a stock fingerprint or approve publication.",flush=True)

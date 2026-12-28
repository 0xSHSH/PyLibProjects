function runner() {
  let worker, rejectRun;
  function stop() {
    worker?.terminate();
    worker = null;
    rejectRun?.(Error("Stopped"));
    rejectRun = null;
  }
  function run(code, input) {
    return new Promise((resolve, reject) => {
      let timer;
      rejectRun = reject;
      function fail(e) {
        clearTimeout(timer);
        reject(e);
        stop();
      }
      function send() {
        clearTimeout(timer);
        timer = setTimeout(
          () =>
            fail(
              Error(
                "Execution stopped after 6 seconds. Reduce the input or check your loop.",
              ),
            ),
          6000,
        );
        worker.postMessage({ code, input });
      }
      let start = !worker;
      if (start) worker = new Worker("./python.js");
      worker.onerror = (e) => fail(Error(e.message || "Python failed to load"));
      worker.onmessage = ({ data }) => {
        if (data.ready) return send();
        if (data.fatal || data.error)
          return fail(Error(data.fatal || data.error));
        clearTimeout(timer);
        rejectRun = null;
        resolve(data.output);
      };
      rejectRun = (e) => {
        clearTimeout(timer);
        reject(e);
      };
      if (start)
        timer = setTimeout(
          () => fail(Error("Loading Python timed out. Refresh and try again.")),
          90000,
        );
      else send();
    });
  }
  return { run, stop };
}

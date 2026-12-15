using System;
using System.IO;
using NUnit.Framework;
using Tolmach;
using Module = Tolmach.Module;

namespace Tolmach.Tests
{
    [TestFixture]
    public sealed class RuntimeReportTests
    {
        [TestCase("Initializing")]
        [TestCase("Disabled")]
        [TestCase("MissingCatalog")]
        [TestCase("Failed")]
        [TestCase("Stopped")]
        public void InactiveStateReplacesAnEarlierSuccessfulFile(string state)
        {
            string directory = Path.Combine(Path.GetTempPath(), "tolmach-report-test-" + Guid.NewGuid().ToString("N"));
            Directory.CreateDirectory(directory);
            string path = Path.Combine(directory, "Tolmach.runtime.txt");
            try
            {
                RuntimeReport old = new RuntimeReport { Status = RuntimeStatus.Active };
                old.Write(path, true, new Module[0], new[] { "old-session-only-marker" });
                Assert.That(File.ReadAllText(path), Does.Contain("Russian active: True"));

                RuntimeReport current = new RuntimeReport { Status = (RuntimeStatus)Enum.Parse(typeof(RuntimeStatus), state) };
                // Even stale language state cannot turn an inactive plugin into an active one.
                current.Write(path, true, new Module[0], new[] { "current-session-note" });
                string actual = File.ReadAllText(path);
                Assert.That(actual, Does.Contain("Session: " + current.SessionId));
                Assert.That(actual, Does.Not.Contain(old.SessionId));
                Assert.That(actual, Does.Contain("Status: " + state));
                Assert.That(actual, Does.Contain("Russian selected: True"));
                Assert.That(actual, Does.Contain("Russian active: False"));
                Assert.That(actual, Does.Not.Contain("old-session-only-marker"));
                Assert.That(actual, Does.Contain("current-session-note"));
            }
            finally
            {
                File.Delete(path);
                Directory.Delete(directory);
            }
        }

        [Test]
        public void RefreshKeepsSessionIdentityButNotOldStatusOrNotes()
        {
            RuntimeReport report = new RuntimeReport();
            string first = report.Render(false, new Module[0], new[] { "initial note" });
            report.Status = RuntimeStatus.Active;
            string next = report.Render(true, new Module[0], new string[0]);
            Assert.That(first, Does.Contain("Session: " + report.SessionId));
            Assert.That(next, Does.Contain("Session: " + report.SessionId));
            Assert.That(next, Does.Contain("Started UTC: " + report.StartedUtc.ToString("o")));
            Assert.That(next, Does.Contain("Status: Active"));
            Assert.That(next, Does.Not.Contain("initial note"));
            Assert.That(next, Does.Not.Contain("Status: Initializing"));
        }

        [Test]
        public void ActivePluginOnAnotherLanguageIsNotRussianActive()
        {
            RuntimeReport report = new RuntimeReport { Status = RuntimeStatus.Active };
            string text = report.Render(false, new Module[0], new string[0]);
            Assert.That(text, Does.Contain("Status: Active"));
            Assert.That(text, Does.Contain("Russian selected: False"));
            Assert.That(text, Does.Contain("Russian active: False"));
        }

        [Test]
        public void StartupSummarizesWarningsOnceAndRetainsEachDetailInTheReport()
        {
            var modules = new[] { new Module { id = "First" }, new Module { id = "Second", ExactVersion = true },
                new Module { id = "Clean", ExactVersion = true } };
            modules[0].Warn("expected version differs");
            modules[0].Warn("missing key");
            modules[0].Warn("missing key");
            modules[1].Warn("missing hook");
            var log = new System.Collections.Generic.List<string>();
            RuntimeReport.LogStartup(modules, true, s => Assert.Fail(s), log.Add);
            Assert.That(log, Has.Count.EqualTo(1));
            Assert.That(log[0], Does.Contain("Loaded 3").And.Contain("Warnings: 3").And.Contain("affected modules: 2")
                .And.Contain("version mismatches: 1").And.Contain("BepInEx/config/Tolmach.runtime.txt").And.Not.Contain("missing"));
            string detail = new RuntimeReport().Render(false, modules, new string[0]);
            Assert.That(detail, Does.Contain("expected version differs").And.Contain("missing key").And.Contain("missing hook"));
        }

        [Test]
        public void CleanStartupOnlyWritesOneInfoLine()
        {
            var log = new System.Collections.Generic.List<string>();
            RuntimeReport.LogStartup(new[] { new Module { ExactVersion = true } }, true, log.Add, s => Assert.Fail(s));
            Assert.That(log, Has.Count.EqualTo(1));
            Assert.That(log[0], Does.Contain("Loaded 1").And.Not.Contain("Warnings"));
        }

        [Test]
        public void UnwritableReportFallsBackToModuleDetailsWithoutPointingAtAnOldFile()
        {
            var m = new Module { id = "Example" };
            m.Warn("missing literal");
            var log = new System.Collections.Generic.List<string>();
            RuntimeReport.LogStartup(new[] { m }, false, s => Assert.Fail(s), log.Add);
            Assert.That(log, Has.Count.EqualTo(2));
            Assert.That(log[0], Does.Not.Contain("Tolmach.runtime.txt"));
            Assert.That(log[1], Is.EqualTo("Example: missing literal"));
        }

        [Test]
        public void ReportRetainsAdapterDetailsAlongsideLanguageAndState()
        {
            Module m = new Module { id = "example", UiAllowed = false };
            m.Warnings.Add("known target missing");
            m.Patches["method"] = new PatchEvidence { method = "method", notPatched = "unsupported boundary" };
            RuntimeReport report = new RuntimeReport { Status = RuntimeStatus.Active };
            string text = report.Render(true, new[] { m }, new[] { "another module: disabled by user" });
            Assert.That(text, Does.Contain("Russian active: True"));
            Assert.That(text, Does.Contain("uiAllowed=False"));
            Assert.That(text, Does.Contain("notPatched=unsupported boundary"));
            Assert.That(text, Does.Contain("WARNING: known target missing"));
            Assert.That(text, Does.Contain("another module: disabled by user"));
            Assert.That(text, Does.Contain("not every untranslated string"));
        }
    }
}

# SNMP MIB module (CISCO-BOOT-HWDIAGS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BOOT-HWDIAGS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:12 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoBootHwDiagsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 696)
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIB.setRevisions(
        ("2009-05-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIB.setLastUpdated("200905120000Z")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: tac@cisco.com")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIB.setDescription("This MIB is used to configure those devices that support boot-time hardware diagnostics. It provides the reports about the respective diagnostic tests executed by the devices as well. Boot-time diagnostics are run after the ROMMON has transferred control to the start code of IOS and before any IOS subsystem has started. Such diagnostics may or may not include those that are destructive to the operation of IOS or communications links that are serviced by IOS and, as such, must be run before IOS has completed booting and before any subsystem has started. During boot-up from either power-on or a reload, and before IOS starts, a loop of all such diagnostics is executed according to the following flow: bank = current_bank for index = 1 to number of diagnostics { if diag[index] is configured AND armed for bank { call diagnostic_function[index]; store results in memory = structure.bank.index; } After all the IOS subsystems have started, one can use either the CLI or this MIB to query the status of the diagnostic tests for each bank. The diagnostic tests are tabulated on the CLI as follows. Information for Hardware Diagnostics Bank 0 (Current bank = 0) Last Boot Next Boot - Diagnostic Ran? Pass/Failed? Configured? Armed? EDAC test YES PASSED YES NO EEPROM test YES PASSED YES NO FPGA(s) test YES FAILED YES NO FPGA Diags: FPGA1:F, FPGA2-REG:P, FPGA2-SRAM:P, FPGA3:F In the table above, there are 3 diagnostic_function categories: EDAC, EEPROM, and FPGA(s). The FPGA category has 4 subtests one associated with FPGA1, two with FPGA2, and one with FPGA3. The MIB shall be used to configure the diagnostic tests to be run on each bank and read the results of the same. The selection of a particular bank to run the tests is hardware- dependent. GLOSSARY CLI - Command Line Interface diags - abbreviation for diagnostics EDAC - Error Detection and Correction EEPROM - Electrically Eraseable Programmable Read-Only Memory FPGA - Field Programmable Gate Array IOS - Internet Operating System MIB - Management Information Base NVRAM - Non-volatile Random Access Memory SRAM - Static Random Access Memory")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoBootHwDiagsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoBootHwDiagsMIBNotifs = _CiscoBootHwDiagsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 0)
)
_CiscoBootHwDiagsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBootHwDiagsMIBObjects = _CiscoBootHwDiagsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1)
)


class _CiscoBootHwDiagsMIBCurrentBank_Type(Unsigned32):
    """Custom type ciscoBootHwDiagsMIBCurrentBank based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CiscoBootHwDiagsMIBCurrentBank_Type.__name__ = "Unsigned32"
_CiscoBootHwDiagsMIBCurrentBank_Object = MibScalar
ciscoBootHwDiagsMIBCurrentBank = _CiscoBootHwDiagsMIBCurrentBank_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 1),
    _CiscoBootHwDiagsMIBCurrentBank_Type()
)
ciscoBootHwDiagsMIBCurrentBank.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBCurrentBank.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBCurrentBank.setDescription("This object identifies the current bank the device has booted with and executed the diagnostic tests.")
_CiscoBootHwDiagsMIBTestTable_Object = MibTable
ciscoBootHwDiagsMIBTestTable = _CiscoBootHwDiagsMIBTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestTable.setDescription("This table gives the list of possible diagnostic test 'categories' that may be configured, armed, and run for each bank. The categories are the same for all banks. In the CLI example given above, the categories are: EDAC test, EEPROM test, and FGPA(s) test.")
_CiscoBootHwDiagsMIBTestEntry_Object = MibTableRow
ciscoBootHwDiagsMIBTestEntry = _CiscoBootHwDiagsMIBTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 2, 1)
)
ciscoBootHwDiagsMIBTestEntry.setIndexNames(
    (0, "CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBTestIndex"),
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestEntry.setDescription("Each entry represents a row in ciscoBootHwDiagsMIBTestTable and corresponds to the information about the various categories of diagnostic tests.")
_CiscoBootHwDiagsMIBTestIndex_Type = Unsigned32
_CiscoBootHwDiagsMIBTestIndex_Object = MibTableColumn
ciscoBootHwDiagsMIBTestIndex = _CiscoBootHwDiagsMIBTestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 2, 1, 1),
    _CiscoBootHwDiagsMIBTestIndex_Type()
)
ciscoBootHwDiagsMIBTestIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestIndex.setDescription("This object uniquely identifies the information about a particular category of test.")


class _CiscoBootHwDiagsMIBTestName_Type(DisplayString):
    """Custom type ciscoBootHwDiagsMIBTestName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(3, 255),
    )


_CiscoBootHwDiagsMIBTestName_Type.__name__ = "DisplayString"
_CiscoBootHwDiagsMIBTestName_Object = MibTableColumn
ciscoBootHwDiagsMIBTestName = _CiscoBootHwDiagsMIBTestName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 2, 1, 2),
    _CiscoBootHwDiagsMIBTestName_Type()
)
ciscoBootHwDiagsMIBTestName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTestName.setDescription("This object represents the name of the diagnostic test.")
_CiscoBootHwDiagsMIBTable_Object = MibTable
ciscoBootHwDiagsMIBTable = _CiscoBootHwDiagsMIBTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBTable.setDescription("The table lists the configuration and results of the tests run on the banks. The results correspond to the execution of the respective tests run at the most recent boot of the device.")
_CiscoBootHwDiagsMIBEntry_Object = MibTableRow
ciscoBootHwDiagsMIBEntry = _CiscoBootHwDiagsMIBEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1)
)
ciscoBootHwDiagsMIBEntry.setIndexNames(
    (0, "CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBBankIndex"),
    (0, "CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBTestIndex"),
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBEntry.setDescription("Each entry represents a row in ciscoBootHwDiagsMIBTable and corresponds to the information about the diagnostic tests for a particular bank.")


class _CiscoBootHwDiagsMIBBankIndex_Type(Unsigned32):
    """Custom type ciscoBootHwDiagsMIBBankIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_CiscoBootHwDiagsMIBBankIndex_Type.__name__ = "Unsigned32"
_CiscoBootHwDiagsMIBBankIndex_Object = MibTableColumn
ciscoBootHwDiagsMIBBankIndex = _CiscoBootHwDiagsMIBBankIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 1),
    _CiscoBootHwDiagsMIBBankIndex_Type()
)
ciscoBootHwDiagsMIBBankIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBBankIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBBankIndex.setDescription("This object, together with ciscoBootHwDiagsMIBTestIndex, uniquely identifies the information about a particular diagnostic test.")


class _CiscoBootHwDiagsMIBLastBootExecuted_Type(TruthValue):
    """Custom type ciscoBootHwDiagsMIBLastBootExecuted based on TruthValue"""
    defaultValue = 2


_CiscoBootHwDiagsMIBLastBootExecuted_Type.__name__ = "TruthValue"
_CiscoBootHwDiagsMIBLastBootExecuted_Object = MibTableColumn
ciscoBootHwDiagsMIBLastBootExecuted = _CiscoBootHwDiagsMIBLastBootExecuted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 2),
    _CiscoBootHwDiagsMIBLastBootExecuted_Type()
)
ciscoBootHwDiagsMIBLastBootExecuted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBLastBootExecuted.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBLastBootExecuted.setDescription("This object represents the execution status of the test. A value of 'true' indicates that the test has been executed on the most recent boot of the device. A value of 'false' indicates that the test has not been executed.")
_CiscoBootHwDiagsMIBLastBootPassed_Type = TruthValue
_CiscoBootHwDiagsMIBLastBootPassed_Object = MibTableColumn
ciscoBootHwDiagsMIBLastBootPassed = _CiscoBootHwDiagsMIBLastBootPassed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 3),
    _CiscoBootHwDiagsMIBLastBootPassed_Type()
)
ciscoBootHwDiagsMIBLastBootPassed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBLastBootPassed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBLastBootPassed.setDescription("This object represents the result of the test on the most recent boot of the device. A value of 'true' indicates that the test passed. A value of 'false' indicates that the test failed.")


class _CiscoBootHwDiagsMIBNextBootConfigured_Type(TruthValue):
    """Custom type ciscoBootHwDiagsMIBNextBootConfigured based on TruthValue"""
    defaultValue = 2


_CiscoBootHwDiagsMIBNextBootConfigured_Type.__name__ = "TruthValue"
_CiscoBootHwDiagsMIBNextBootConfigured_Object = MibTableColumn
ciscoBootHwDiagsMIBNextBootConfigured = _CiscoBootHwDiagsMIBNextBootConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 4),
    _CiscoBootHwDiagsMIBNextBootConfigured_Type()
)
ciscoBootHwDiagsMIBNextBootConfigured.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBNextBootConfigured.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBNextBootConfigured.setDescription("This object indicates the action to be taken on this bank at the next boot. A value of 'true' indicates that the test identified by ciscoBootHwDiagsMIBTestName will be executed at the next boot, provided the device chooses this bank for diagnosis.")


class _CiscoBootHwDiagsMIBNextBootArmed_Type(TruthValue):
    """Custom type ciscoBootHwDiagsMIBNextBootArmed based on TruthValue"""
    defaultValue = 2


_CiscoBootHwDiagsMIBNextBootArmed_Type.__name__ = "TruthValue"
_CiscoBootHwDiagsMIBNextBootArmed_Object = MibTableColumn
ciscoBootHwDiagsMIBNextBootArmed = _CiscoBootHwDiagsMIBNextBootArmed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 5),
    _CiscoBootHwDiagsMIBNextBootArmed_Type()
)
ciscoBootHwDiagsMIBNextBootArmed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBNextBootArmed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBNextBootArmed.setDescription("A value of 'true' indicates that, for a particular numbered bank, all the configured tests for that same numbered bank are run.")


class _CiscoBootHwDiagsMIBConfigCode_Type(Unsigned32):
    """Custom type ciscoBootHwDiagsMIBConfigCode based on Unsigned32"""
    defaultValue = 0


_CiscoBootHwDiagsMIBConfigCode_Type.__name__ = "Unsigned32"
_CiscoBootHwDiagsMIBConfigCode_Object = MibTableColumn
ciscoBootHwDiagsMIBConfigCode = _CiscoBootHwDiagsMIBConfigCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 6),
    _CiscoBootHwDiagsMIBConfigCode_Type()
)
ciscoBootHwDiagsMIBConfigCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBConfigCode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBConfigCode.setDescription("This object provides additional optional detailed configuration options (sub-tests configurations) for a diagnostics test category. The decoding of this unsigned 32-bit integer is platform-specific and allows for many platform-specific configurations. For the CLI example above, a ciscoBootHwDiagsMIBConfigCode for the FPGA(s) test category will cause all FPGA tests to be disabled, whereas, a ciscoBootHwDiagsMIBConfigCode of 1 will enable FPGA1 test. A ciscoBootHwDiagsMIBConfigCode of 3 will enable FPGA1 AND FPGA2-subtest1, and so forth (since there is only one test for FPGA1, but two tests for FPGA2). Hence the encoding is platform dependent and flexible.")
_CiscoBootHwDiagsMIBResultCode_Type = Unsigned32
_CiscoBootHwDiagsMIBResultCode_Object = MibTableColumn
ciscoBootHwDiagsMIBResultCode = _CiscoBootHwDiagsMIBResultCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 1, 3, 1, 7),
    _CiscoBootHwDiagsMIBResultCode_Type()
)
ciscoBootHwDiagsMIBResultCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBResultCode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBResultCode.setDescription("This object represents a return code that may be mapped to detailed testresults in an analogous way to how the ciscoBootHwDiagsMIBConfigCode is mapped to configurations. That is, for the CLI example above, a ciscoBootHwDiagsMIBResultCode of F (hex) indicates that all FPGA tests passed. A ciscoBootHwDiagsMIBResultCode of 1 (hex), indicates that ONLY FPGA1 test passed. A ciscoBootHwDiagsMIBResultCode of 3 (hex) indicates that only FPGA1 AND FPGA2-subtest1 passed, and so forth (since there is only one test for FPGA1, but two tests for FPGA2). Hence the encoding is platform dependent and flexible.")
_CiscoBootHwDiagsMIBConform_ObjectIdentity = ObjectIdentity
ciscoBootHwDiagsMIBConform = _CiscoBootHwDiagsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 2)
)
_CiscoBootHwDiagsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoBootHwDiagsMIBCompliances = _CiscoBootHwDiagsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 2, 1)
)
_CiscoBootHwDiagsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoBootHwDiagsMIBGroups = _CiscoBootHwDiagsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 2, 2)
)

# Managed Objects groups

ciscoBootHwDiagsMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 2, 2, 1)
)
ciscoBootHwDiagsMIBMainObjectGroup.setObjects(
      *(("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBCurrentBank"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBTestName"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBLastBootExecuted"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBLastBootPassed"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBNextBootConfigured"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBNextBootArmed"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBConfigCode"),
        ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBResultCode"))
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBMainObjectGroup.setDescription("This group represents the information about the banks and the diagnostic tests run on them.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoBootHwDiagsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 696, 2, 1, 1)
)
ciscoBootHwDiagsMIBCompliance.setObjects(
    ("CISCO-BOOT-HWDIAGS-MIB", "ciscoBootHwDiagsMIBMainObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBootHwDiagsMIBCompliance.setDescription("The compliance statement for the entities that implement the ciscoBootHwDiagsMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BOOT-HWDIAGS-MIB",
    **{"ciscoBootHwDiagsMIB": ciscoBootHwDiagsMIB,
       "ciscoBootHwDiagsMIBNotifs": ciscoBootHwDiagsMIBNotifs,
       "ciscoBootHwDiagsMIBObjects": ciscoBootHwDiagsMIBObjects,
       "ciscoBootHwDiagsMIBCurrentBank": ciscoBootHwDiagsMIBCurrentBank,
       "ciscoBootHwDiagsMIBTestTable": ciscoBootHwDiagsMIBTestTable,
       "ciscoBootHwDiagsMIBTestEntry": ciscoBootHwDiagsMIBTestEntry,
       "ciscoBootHwDiagsMIBTestIndex": ciscoBootHwDiagsMIBTestIndex,
       "ciscoBootHwDiagsMIBTestName": ciscoBootHwDiagsMIBTestName,
       "ciscoBootHwDiagsMIBTable": ciscoBootHwDiagsMIBTable,
       "ciscoBootHwDiagsMIBEntry": ciscoBootHwDiagsMIBEntry,
       "ciscoBootHwDiagsMIBBankIndex": ciscoBootHwDiagsMIBBankIndex,
       "ciscoBootHwDiagsMIBLastBootExecuted": ciscoBootHwDiagsMIBLastBootExecuted,
       "ciscoBootHwDiagsMIBLastBootPassed": ciscoBootHwDiagsMIBLastBootPassed,
       "ciscoBootHwDiagsMIBNextBootConfigured": ciscoBootHwDiagsMIBNextBootConfigured,
       "ciscoBootHwDiagsMIBNextBootArmed": ciscoBootHwDiagsMIBNextBootArmed,
       "ciscoBootHwDiagsMIBConfigCode": ciscoBootHwDiagsMIBConfigCode,
       "ciscoBootHwDiagsMIBResultCode": ciscoBootHwDiagsMIBResultCode,
       "ciscoBootHwDiagsMIBConform": ciscoBootHwDiagsMIBConform,
       "ciscoBootHwDiagsMIBCompliances": ciscoBootHwDiagsMIBCompliances,
       "ciscoBootHwDiagsMIBCompliance": ciscoBootHwDiagsMIBCompliance,
       "ciscoBootHwDiagsMIBGroups": ciscoBootHwDiagsMIBGroups,
       "ciscoBootHwDiagsMIBMainObjectGroup": ciscoBootHwDiagsMIBMainObjectGroup}
)

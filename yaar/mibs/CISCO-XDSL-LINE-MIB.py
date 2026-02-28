# SNMP MIB module (CISCO-XDSL-LINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-XDSL-LINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:58 2026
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

(adslLineConfProfileEntry,) = mibBuilder.importSymbols(
    "ADSL-LINE-MIB",
    "adslLineConfProfileEntry")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoXdslLineMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 204)
)
if mibBuilder.loadTexts:
    ciscoXdslLineMIB.setRevisions(
        ("2001-02-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoXdslLineMIB.setLastUpdated("200102100000Z")
if mibBuilder.loadTexts:
    ciscoXdslLineMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoXdslLineMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dslam@cisco.com")
if mibBuilder.loadTexts:
    ciscoXdslLineMIB.setDescription("The tables defined by this MIB module contain a collection of managed objects that are general in nature and apply to different types of modems. The structure of this module resembles the ADSL-LINE-MIB, CISCO-SDSL-LINE-MIB, ADSL-DMT-LINE-MIB, CISCO-ADSL-DMT-LINE-MIB, etc. Observe that the tables in this module do not necessarily extend the tables defined by the these mibs. Currently, only the table that contains the configuration information extends the profile tables defined by the above modules. Mib objects must fulfill the following criteria to be contained in this mib module: 1) The ADSL-LINE-MIB or the modem specific mibs such as CISCO-SDSL-LINE-MIB, CISCO-ADSL-DMT-LINE-MIB, etc. does not already contain a managed object representing the same information. 2) The mibs object must NOT be technology dependent, they must apply to various types of DSL modems, e.g. IDSL, SDSL, ADSL, etc. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** ADSL - Asymmetric Digital Subscriber Line. ATM - Asynchronous Transfer Mode. XTU-C - xDSL Transceiver Unit, Central Office end. XTU-R - xDSL Transceiver Unit, Remote terminal end. BER - Bit Error Ratio. BERT - Bit Error Ratio Test. DSP - Digital Signal Processor. DSL - Digital Subscriber Line. IDSL - IDSN Digital Subscriber Line. SDSL - Symetric Digital Subscriber Line. xDSL - Group term used to refer to ADSL, HDSL, SDSL, VDSL, IDSL, etc. All are digital technologies using existing copper lines provided by the thelephone companies.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoXdslLineMIBObjects_ObjectIdentity = ObjectIdentity
ciscoXdslLineMIBObjects = _CiscoXdslLineMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1)
)
_CXdslLineTable_Object = MibTable
cXdslLineTable = _CXdslLineTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 1)
)
if mibBuilder.loadTexts:
    cXdslLineTable.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineTable.setDescription("This table contains enterprise-specific line parameters for XTU-C class xDSL devices supported by the system.")
_CXdslLineEntry_Object = MibTableRow
cXdslLineEntry = _CXdslLineEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 1, 1)
)
cXdslLineEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cXdslLineEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineEntry.setDescription("A set of enterprise-specific xDSL line parameters for an XTU-C class device. There exists an entry for each ifEntry with an ifType of xDSL such as adsl, sdsl, idsl, etc. that are supported by the system.")
_CXdslLineTimeSinceLastChange_Type = TimeTicks
_CXdslLineTimeSinceLastChange_Object = MibTableColumn
cXdslLineTimeSinceLastChange = _CXdslLineTimeSinceLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 1, 1, 1),
    _CXdslLineTimeSinceLastChange_Type()
)
cXdslLineTimeSinceLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslLineTimeSinceLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineTimeSinceLastChange.setDescription("Represents the time elapsed since the status of this interface was last changed.")
_CXdslLineNoOfChanges_Type = Counter32
_CXdslLineNoOfChanges_Object = MibTableColumn
cXdslLineNoOfChanges = _CXdslLineNoOfChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 1, 1, 2),
    _CXdslLineNoOfChanges_Type()
)
cXdslLineNoOfChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslLineNoOfChanges.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineNoOfChanges.setDescription("Represents the number of changes of the interface status since last reset of the agent or since a XTU-C modem was installed.")
_CXdslTestTable_Object = MibTable
cXdslTestTable = _CXdslTestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2)
)
if mibBuilder.loadTexts:
    cXdslTestTable.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestTable.setDescription("This table contains enterprise-specific test parameters initiated by the XTU-C class devices supported by the system.")
_CXdslTestEntry_Object = MibTableRow
cXdslTestEntry = _CXdslTestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1)
)
cXdslTestEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cXdslTestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestEntry.setDescription("A set of enterprise-specific test parameters for an XTU-C class xDSL device. There exists an entry for each ifEntry with an ifType of xDSL such as adsl, sdsl, idsl, etc. that are supported by the system.")


class _CXdslTestStatus_Type(Integer32):
    """Custom type cXdslTestStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2),
          ("passed", 3),
          ("failed", 4),
          ("aborted", 5))
    )


_CXdslTestStatus_Type.__name__ = "Integer32"
_CXdslTestStatus_Object = MibTableColumn
cXdslTestStatus = _CXdslTestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 1),
    _CXdslTestStatus_Type()
)
cXdslTestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslTestStatus.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestStatus.setDescription("Represents status of the test per port. Once a test is completed or aborted, the status remains at passed, failed, or aborted until user clears it by setting cXdslTestTrigger to clear or starts a new test. This object will return 'passed' if there are no cXdslTestBertErrors and no cXdslTestBertBitErrors")


class _CXdslTestType_Type(Integer32):
    """Custom type cXdslTestType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("bertDigitalLocal", 2),
          ("bertAnalogLocal", 3),
          ("bertDigitalRemote", 4),
          ("bertAnalogRemote", 5),
          ("other", 6))
    )


_CXdslTestType_Type.__name__ = "Integer32"
_CXdslTestType_Object = MibTableColumn
cXdslTestType = _CXdslTestType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 2),
    _CXdslTestType_Type()
)
cXdslTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXdslTestType.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestType.setDescription("The type of test to be performed. The test duration is determined by cXdslTestTime. All the test types inhibit the service on that line. The agent will only change cXdslTestType, if no test is active on the targeted port. The XTU-C may support other test types that are not defined in this mib, if such test is running this object will have a value of 'other'. cXdslTestTrigger will start the test when set to start.")


class _CXdslTestTrigger_Type(Integer32):
    """Custom type cXdslTestTrigger based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("stop", 1),
          ("start", 2),
          ("clear", 3),
          ("ready", 4))
    )


_CXdslTestTrigger_Type.__name__ = "Integer32"
_CXdslTestTrigger_Object = MibTableColumn
cXdslTestTrigger = _CXdslTestTrigger_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 3),
    _CXdslTestTrigger_Type()
)
cXdslTestTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXdslTestTrigger.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestTrigger.setDescription("Starts, stops (aborts) a test in progress or clears the test results. The agent will only start a new test, if no test is active on the targeted port. The value of this object returns 'ready' when read, the value cannot be set to 'ready'. The cXdslTestTrigger value affects cXdslTestStatus as following: value current TestStatus --> new TestStatus ----- ------------------ -------------- start inactive/pass/fail/ active aborted stop active aborted clear pass/fail/aborted inactive All other combinations will result in error, for instance, starting a test may fail due to a test already in progress. Likewise, stopping a test NOT in progress will result in an error. The value of cXdslTestType, cXdslTestStatus and cXdslTestTime will remain in the system until cleared or until the the agent is reset. When this object is set to 'clear' the test results are cleared, cXdslTestType is set to none and cXdslTestStatus is set to inactive. The 'old' test results will remain until completion of a 'new' test if test results are not cleared ")


class _CXdslTestTime_Type(Integer32):
    """Custom type cXdslTestTime based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_CXdslTestTime_Type.__name__ = "Integer32"
_CXdslTestTime_Object = MibTableColumn
cXdslTestTime = _CXdslTestTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 4),
    _CXdslTestTime_Type()
)
cXdslTestTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXdslTestTime.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cXdslTestTime.setDescription("Test duration. Time interval between 1 - 30 minutes. ")


class _CXdslTestBertErrors_Type(Bits):
    """Custom type cXdslTestBertErrors based on Bits"""
    namedValues = NamedValues(
        *(("noError", 0),
          ("cpeBertAborted", 1),
          ("lostCpeSync", 2),
          ("noCpeSync", 3),
          ("noCpeResults", 4),
          ("coBertAborted", 5),
          ("lostCoSync", 6),
          ("noCoSync", 7))
    )

_CXdslTestBertErrors_Type.__name__ = "Bits"
_CXdslTestBertErrors_Object = MibTableColumn
cXdslTestBertErrors = _CXdslTestBertErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 5),
    _CXdslTestBertErrors_Type()
)
cXdslTestBertErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslTestBertErrors.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestBertErrors.setDescription("Errors during BERT test. The test will abort if any BERT errors occur. Note: that even if there are no BERT errors the test can still fail due to BertBitErrors. Bit Description --- ----------- 0 No BERT errors 1 XTU-R BERT aborted 2 XTU-R lost sync during BERT 3 XTU-R never got in sync 4 No XTU-R BERT results 5 XTU-C BERT aborted 6 XTU-C lost sync during BERT 7 XTU-C never got in sync")


class _CXdslTestBertBitErrors_Type(Unsigned32):
    """Custom type cXdslTestBertBitErrors based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CXdslTestBertBitErrors_Type.__name__ = "Unsigned32"
_CXdslTestBertBitErrors_Object = MibTableColumn
cXdslTestBertBitErrors = _CXdslTestBertBitErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 6),
    _CXdslTestBertBitErrors_Type()
)
cXdslTestBertBitErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslTestBertBitErrors.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestBertBitErrors.setDescription("This value represents the number of BERT bit errors accumulated during the test duration, the value may not be available until completion of the test. The test will fail if this value is greater than 0.")


class _CXdslTestBertRunTime_Type(Integer32):
    """Custom type cXdslTestBertRunTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1800),
    )


_CXdslTestBertRunTime_Type.__name__ = "Integer32"
_CXdslTestBertRunTime_Object = MibTableColumn
cXdslTestBertRunTime = _CXdslTestBertRunTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 7),
    _CXdslTestBertRunTime_Type()
)
cXdslTestBertRunTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslTestBertRunTime.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestBertRunTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cXdslTestBertRunTime.setDescription("This value represents the BERT run time in seconds, the value may not be available until completion of the test.")


class _CXdslTestBertBitRate_Type(Integer32):
    """Custom type cXdslTestBertBitRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 20000000),
    )


_CXdslTestBertBitRate_Type.__name__ = "Integer32"
_CXdslTestBertBitRate_Object = MibTableColumn
cXdslTestBertBitRate = _CXdslTestBertBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 2, 1, 8),
    _CXdslTestBertBitRate_Type()
)
cXdslTestBertBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cXdslTestBertBitRate.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestBertBitRate.setUnits("bps")
if mibBuilder.loadTexts:
    cXdslTestBertBitRate.setDescription("This value represents the BERT bitrate in bps that was detected during the BERT test, the value may not be available until completion of the test.")
_CXdslModeTable_Object = MibTable
cXdslModeTable = _CXdslModeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 3)
)
if mibBuilder.loadTexts:
    cXdslModeTable.setStatus("current")
if mibBuilder.loadTexts:
    cXdslModeTable.setDescription("This table contains enterprise-specific mode parameters initiated by the XTU-C class devices supported by the system.")
_CXdslModeEntry_Object = MibTableRow
cXdslModeEntry = _CXdslModeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 3, 1)
)
cXdslModeEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cXdslModeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXdslModeEntry.setDescription("A set of enterprise-specific mode parameters for an XTU-C class xDSL device. There exists an entry for each ifEntry with an ifType of xDSL such as adsl, sdsl, idsl, etc. that are supported by the system.")


class _CXdslModeLoopback_Type(Integer32):
    """Custom type cXdslModeLoopback based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("loopbackAnalogLocal", 2),
          ("loopbackDigitalLocal", 3),
          ("loopbackAnalogRemote", 4),
          ("loopbackDigitalRemote", 5),
          ("other", 6))
    )


_CXdslModeLoopback_Type.__name__ = "Integer32"
_CXdslModeLoopback_Object = MibTableColumn
cXdslModeLoopback = _CXdslModeLoopback_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 3, 1, 1),
    _CXdslModeLoopback_Type()
)
cXdslModeLoopback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXdslModeLoopback.setStatus("current")
if mibBuilder.loadTexts:
    cXdslModeLoopback.setDescription("The value of this object specifies the loopback mode of this interface. The interface will stay in loopback mode until this object is set to disabled. The XTU-C may support other mode types that are not defined in this mib, if such mode is running, this object will have a value of 'other'. The loopback modes will inhibit the service on that line.")


class _CXdslModeSpectrum_Type(Integer32):
    """Custom type cXdslModeSpectrum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("spectrum1", 2),
          ("spectrum2", 3),
          ("spectrum3", 4),
          ("spectrum4", 5),
          ("spectrum5", 6),
          ("spectrum6", 7))
    )


_CXdslModeSpectrum_Type.__name__ = "Integer32"
_CXdslModeSpectrum_Object = MibTableColumn
cXdslModeSpectrum = _CXdslModeSpectrum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 3, 1, 2),
    _CXdslModeSpectrum_Type()
)
cXdslModeSpectrum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cXdslModeSpectrum.setStatus("current")
if mibBuilder.loadTexts:
    cXdslModeSpectrum.setDescription("The value of this object specifies the spectrum mode of this interface. The interface will stay in spectrum mode until this object is set to disabled. The modes will inhibit the service on that line. Not all spectrum modes are avaiable for all types of modems. The modes translate as follows: sdsl & shdsl ------------ spectrum1 = tx-1 spectrum2 = tx-3 spectrum3 = tx+1 spectrum4 = tx+3 spectrum5 = spec2PT spectrum6 = spec4PT dmt --- spectrum1 = reverb spectrum2 = medley spectrum3 = pilot spectrum4 = not supported spectrum5 = not supported spectrum6 = not supported cap --- spectrum1 = 136k spectrum2 = 340k spectrum3 = 680k spectrum4 = 952k spectrum5 = not supported spectrum6 = not supported ")
_CXdslLineConfProfileTable_Object = MibTable
cXdslLineConfProfileTable = _CXdslLineConfProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 4)
)
if mibBuilder.loadTexts:
    cXdslLineConfProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineConfProfileTable.setDescription("This table extends the adslLineConfProfileTable and contains enterprise-specific xDSL configuration information. Entries in this table apply to more than one type of DSL modems")
_CXdslLineConfProfileEntry_Object = MibTableRow
cXdslLineConfProfileEntry = _CXdslLineConfProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cXdslLineConfProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineConfProfileEntry.setDescription("A configuration profile containing enterprise-specific xDSL line configuration information. An entry exist in this table for every profile created by adslLineConfProfileRowStatus which will also modify or delete an existing row in this table.")


class _CXdslLineConfPayloadScrambled_Type(TruthValue):
    """Custom type cXdslLineConfPayloadScrambled based on TruthValue"""
    defaultValue = 1


_CXdslLineConfPayloadScrambled_Type.__name__ = "TruthValue"
_CXdslLineConfPayloadScrambled_Object = MibTableColumn
cXdslLineConfPayloadScrambled = _CXdslLineConfPayloadScrambled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 4, 1, 1),
    _CXdslLineConfPayloadScrambled_Type()
)
cXdslLineConfPayloadScrambled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cXdslLineConfPayloadScrambled.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineConfPayloadScrambled.setDescription("This object specifies whether ATM Payload Scrambling is enabled for this profile.")


class _CXdslLineConfAlarmsEnabled_Type(TruthValue):
    """Custom type cXdslLineConfAlarmsEnabled based on TruthValue"""
    defaultValue = 2


_CXdslLineConfAlarmsEnabled_Type.__name__ = "TruthValue"
_CXdslLineConfAlarmsEnabled_Object = MibTableColumn
cXdslLineConfAlarmsEnabled = _CXdslLineConfAlarmsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 4, 1, 2),
    _CXdslLineConfAlarmsEnabled_Type()
)
cXdslLineConfAlarmsEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cXdslLineConfAlarmsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineConfAlarmsEnabled.setDescription("This object specifies whether Alarms are enabled for this profile.")


class _CXdslLineConfLinkUpDownTrap_Type(TruthValue):
    """Custom type cXdslLineConfLinkUpDownTrap based on TruthValue"""
    defaultValue = 2


_CXdslLineConfLinkUpDownTrap_Type.__name__ = "TruthValue"
_CXdslLineConfLinkUpDownTrap_Object = MibTableColumn
cXdslLineConfLinkUpDownTrap = _CXdslLineConfLinkUpDownTrap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 1, 4, 1, 3),
    _CXdslLineConfLinkUpDownTrap_Type()
)
cXdslLineConfLinkUpDownTrap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cXdslLineConfLinkUpDownTrap.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineConfLinkUpDownTrap.setDescription("This object specifies whether Link Up/Down traps are enabled for this profile.")
_CiscoXdslLineMIBConformance_ObjectIdentity = ObjectIdentity
ciscoXdslLineMIBConformance = _CiscoXdslLineMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3)
)
_CiscoXdslLineMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoXdslLineMIBCompliances = _CiscoXdslLineMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 1)
)
_CiscoXdslLineMIBGroups_ObjectIdentity = ObjectIdentity
ciscoXdslLineMIBGroups = _CiscoXdslLineMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 2)
)
adslLineConfProfileEntry.registerAugmentions(
    ("CISCO-XDSL-LINE-MIB",
     "cXdslLineConfProfileEntry")
)
cXdslLineConfProfileEntry.setIndexNames(*adslLineConfProfileEntry.getIndexNames())

# Managed Objects groups

cXdslLineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 2, 1)
)
cXdslLineGroup.setObjects(
      *(("CISCO-XDSL-LINE-MIB", "cXdslLineTimeSinceLastChange"),
        ("CISCO-XDSL-LINE-MIB", "cXdslLineNoOfChanges"))
)
if mibBuilder.loadTexts:
    cXdslLineGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineGroup.setDescription("A collection of managed objects defining the enterprise- specific attributes of a xDSL line.")

cXdslLineConfProfileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 2, 2)
)
cXdslLineConfProfileGroup.setObjects(
      *(("CISCO-XDSL-LINE-MIB", "cXdslLineConfPayloadScrambled"),
        ("CISCO-XDSL-LINE-MIB", "cXdslLineConfAlarmsEnabled"),
        ("CISCO-XDSL-LINE-MIB", "cXdslLineConfLinkUpDownTrap"))
)
if mibBuilder.loadTexts:
    cXdslLineConfProfileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXdslLineConfProfileGroup.setDescription("A collection of managed objects defining the enterprise-specific line configuration information associated with one or more xDSL XTU-C class devices.")

cXdslTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 2, 3)
)
cXdslTestGroup.setObjects(
      *(("CISCO-XDSL-LINE-MIB", "cXdslTestStatus"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestType"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestTrigger"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestTime"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestBertErrors"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestBertBitErrors"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestBertRunTime"),
        ("CISCO-XDSL-LINE-MIB", "cXdslTestBertBitRate"))
)
if mibBuilder.loadTexts:
    cXdslTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXdslTestGroup.setDescription("A collection of managed objects defining the enterprise-specific test options associated with one or more xDSL XTU-C class devices. Implemention of this group is optional.")

cXdslModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 2, 4)
)
cXdslModeGroup.setObjects(
      *(("CISCO-XDSL-LINE-MIB", "cXdslModeLoopback"),
        ("CISCO-XDSL-LINE-MIB", "cXdslModeSpectrum"))
)
if mibBuilder.loadTexts:
    cXdslModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cXdslModeGroup.setDescription("A collection of managed objects defining the enterprise-specific line mode options associated with one or more xDSL XTU-C class devices. Implemention of this group is optional.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoXdslLineMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 204, 3, 1, 1)
)
ciscoXdslLineMIBCompliance.setObjects(
      *(("CISCO-XDSL-LINE-MIB", "cXdslLineGroup"),
        ("CISCO-XDSL-LINE-MIB", "cXdslLineConfProfileGroup"))
)
if mibBuilder.loadTexts:
    ciscoXdslLineMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoXdslLineMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-XDSL-LINE-MIB. Implementation of this MIB is mandatory for any platform that supports one or more xDSL type interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-XDSL-LINE-MIB",
    **{"ciscoXdslLineMIB": ciscoXdslLineMIB,
       "ciscoXdslLineMIBObjects": ciscoXdslLineMIBObjects,
       "cXdslLineTable": cXdslLineTable,
       "cXdslLineEntry": cXdslLineEntry,
       "cXdslLineTimeSinceLastChange": cXdslLineTimeSinceLastChange,
       "cXdslLineNoOfChanges": cXdslLineNoOfChanges,
       "cXdslTestTable": cXdslTestTable,
       "cXdslTestEntry": cXdslTestEntry,
       "cXdslTestStatus": cXdslTestStatus,
       "cXdslTestType": cXdslTestType,
       "cXdslTestTrigger": cXdslTestTrigger,
       "cXdslTestTime": cXdslTestTime,
       "cXdslTestBertErrors": cXdslTestBertErrors,
       "cXdslTestBertBitErrors": cXdslTestBertBitErrors,
       "cXdslTestBertRunTime": cXdslTestBertRunTime,
       "cXdslTestBertBitRate": cXdslTestBertBitRate,
       "cXdslModeTable": cXdslModeTable,
       "cXdslModeEntry": cXdslModeEntry,
       "cXdslModeLoopback": cXdslModeLoopback,
       "cXdslModeSpectrum": cXdslModeSpectrum,
       "cXdslLineConfProfileTable": cXdslLineConfProfileTable,
       "cXdslLineConfProfileEntry": cXdslLineConfProfileEntry,
       "cXdslLineConfPayloadScrambled": cXdslLineConfPayloadScrambled,
       "cXdslLineConfAlarmsEnabled": cXdslLineConfAlarmsEnabled,
       "cXdslLineConfLinkUpDownTrap": cXdslLineConfLinkUpDownTrap,
       "ciscoXdslLineMIBConformance": ciscoXdslLineMIBConformance,
       "ciscoXdslLineMIBCompliances": ciscoXdslLineMIBCompliances,
       "ciscoXdslLineMIBCompliance": ciscoXdslLineMIBCompliance,
       "ciscoXdslLineMIBGroups": ciscoXdslLineMIBGroups,
       "cXdslLineGroup": cXdslLineGroup,
       "cXdslLineConfProfileGroup": cXdslLineConfProfileGroup,
       "cXdslTestGroup": cXdslTestGroup,
       "cXdslModeGroup": cXdslModeGroup}
)

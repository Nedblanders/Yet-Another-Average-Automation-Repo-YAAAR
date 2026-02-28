# SNMP MIB module (CISCO-SEU-MITIGATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SEU-MITIGATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:12 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSeuMitigationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 701)
)
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIB.setRevisions(
        ("2009-06-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIB.setLastUpdated("200906240000Z")
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-seu-mitigation@cisco.com")
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIB.setDescription("This MIB reports the status of non-automatic and automatic, rate-adaptive Single Event Upset (SEU) mitigation algorithms and adjusts their parameters, as well as reports the effects of those mitigations on memories, caches, and registers. SEU mitigation allows Cisco IOS to run on radiation tolerant hardware deployed in a geosynchronous Earth orbit satellites for IP communications. One of the challenges in deploying equipment in such an environment is the impact that radiation has on digital circuits. A Single Event Upset (SEU) occurs when the hardware is exposed to energetic ions and protons in the space environment. The value stored in a bit of information can change when a large enough charge is deposited on the digital circuit. This leads to adverse effects in the operation of the software; in this case Cisco IOS. While steps have been taken to reduce the occurrence of SEUs through the use of radiation tolerant hardware, these steps do not eliminate the threat. A critical requirement in running IOS on such platforms is the utilization of SEU mitigation strategies to reduce the impact of such events on the operation of the Cisco device. GLOSSARY SEU : Acronym for 'Single Event Upset' : A hardware disruption caused when hardware is exposed to energetic ions and protons. scrub : An algorithm that periodically refreshes memory, cache or register contents by various means.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSeuMitigationMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSeuMitigationMIBNotifs = _CiscoSeuMitigationMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 0)
)
_CiscoSeuMitigationMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSeuMitigationMIBObjects = _CiscoSeuMitigationMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1)
)
_CsmScrubTable_Object = MibTable
csmScrubTable = _CsmScrubTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1)
)
if mibBuilder.loadTexts:
    csmScrubTable.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubTable.setDescription("This table provides the configuration settings for the scrub algorithms. All entries are added with the SEU subsystem is initialized.")
_CsmScrubEntry_Object = MibTableRow
csmScrubEntry = _CsmScrubEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1)
)
csmScrubEntry.setIndexNames(
    (0, "CISCO-SEU-MITIGATION-MIB", "csmScrubIndex"),
)
if mibBuilder.loadTexts:
    csmScrubEntry.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubEntry.setDescription("This object represents an entry in the csmScrubConfigTable.")


class _CsmScrubIndex_Type(Unsigned32):
    """Custom type csmScrubIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CsmScrubIndex_Type.__name__ = "Unsigned32"
_CsmScrubIndex_Object = MibTableColumn
csmScrubIndex = _CsmScrubIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 1),
    _CsmScrubIndex_Type()
)
csmScrubIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csmScrubIndex.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubIndex.setDescription("This object uniquely identifies the csmScrubEntry.")
_CsmScrubEntPhysicalIndex_Type = EntPhysicalIndexOrZero
_CsmScrubEntPhysicalIndex_Object = MibTableColumn
csmScrubEntPhysicalIndex = _CsmScrubEntPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 2),
    _CsmScrubEntPhysicalIndex_Type()
)
csmScrubEntPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubEntPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubEntPhysicalIndex.setDescription("This object represents the EntityPhysicalIndex (from the ENTITY-MIB) corresponding to the physical entity upon which the scrub or SEU-mitigation is being performed.")
_CsmScrubScrubName_Type = DisplayString
_CsmScrubScrubName_Object = MibTableColumn
csmScrubScrubName = _CsmScrubScrubName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 3),
    _CsmScrubScrubName_Type()
)
csmScrubScrubName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubScrubName.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubScrubName.setDescription("This object represents the name of the particular scrub or SEU algorithm, such as Memory Scrub, Register Scrub, etc.")
_CsmScrubRateAdaptive_Type = TruthValue
_CsmScrubRateAdaptive_Object = MibTableColumn
csmScrubRateAdaptive = _CsmScrubRateAdaptive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 4),
    _CsmScrubRateAdaptive_Type()
)
csmScrubRateAdaptive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubRateAdaptive.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubRateAdaptive.setDescription("This object indicates whether the scrub or SEU algorithm is rate-adaptive. The values provided by objects csmScrubDeltaInterval, csmScrubRetryInterval, and csmScrubThresholdInterval are only applicable when this object is set to 'true'. true : Algorithm is rate-adaptive. false : Algorithm is NOT rate-adaptive.")
_CsmScrubAlgorithmEnabled_Type = TruthValue
_CsmScrubAlgorithmEnabled_Object = MibTableColumn
csmScrubAlgorithmEnabled = _CsmScrubAlgorithmEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 5),
    _CsmScrubAlgorithmEnabled_Type()
)
csmScrubAlgorithmEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubAlgorithmEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubAlgorithmEnabled.setDescription("This object indicates whether the SEU algorithm is enabled. true : Algorithm is enabled false : Algorithm is disabled")


class _CsmScrubRunInterval_Type(Unsigned32):
    """Custom type csmScrubRunInterval based on Unsigned32"""
    defaultValue = 60


_CsmScrubRunInterval_Type.__name__ = "Unsigned32"
_CsmScrubRunInterval_Object = MibTableColumn
csmScrubRunInterval = _CsmScrubRunInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 6),
    _CsmScrubRunInterval_Type()
)
csmScrubRunInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubRunInterval.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubRunInterval.setDescription("This object represents the amount of wait time between when a scrub algorithm finishes its current run and begins its next run.")


class _CsmScrubRunIntervalUnits_Type(DisplayString):
    """Custom type csmScrubRunIntervalUnits based on DisplayString"""
    defaultValue = OctetString("Minutes")


_CsmScrubRunIntervalUnits_Type.__name__ = "DisplayString"
_CsmScrubRunIntervalUnits_Object = MibTableColumn
csmScrubRunIntervalUnits = _CsmScrubRunIntervalUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 7),
    _CsmScrubRunIntervalUnits_Type()
)
csmScrubRunIntervalUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubRunIntervalUnits.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubRunIntervalUnits.setDescription("This object represents the units for csmScrubRunInterval.")


class _CsmScrubDeltaInterval_Type(Unsigned32):
    """Custom type csmScrubDeltaInterval based on Unsigned32"""
    defaultValue = 10


_CsmScrubDeltaInterval_Type.__name__ = "Unsigned32"
_CsmScrubDeltaInterval_Object = MibTableColumn
csmScrubDeltaInterval = _CsmScrubDeltaInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 8),
    _CsmScrubDeltaInterval_Type()
)
csmScrubDeltaInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubDeltaInterval.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubDeltaInterval.setDescription("This object represents the amount of time that a rate-adaptive scrub algorithm increases or decreases the csmScrubRunInterval. The scrub interval is decreased when an error interrupt occurs and the cScrubThresholdIntervalCount is exceeded. The scrub interval is increased when the scrub retry timer expires.")


class _CsmScrubDeltaIntervalUnits_Type(DisplayString):
    """Custom type csmScrubDeltaIntervalUnits based on DisplayString"""
    defaultValue = OctetString("Minutes")


_CsmScrubDeltaIntervalUnits_Type.__name__ = "DisplayString"
_CsmScrubDeltaIntervalUnits_Object = MibTableColumn
csmScrubDeltaIntervalUnits = _CsmScrubDeltaIntervalUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 9),
    _CsmScrubDeltaIntervalUnits_Type()
)
csmScrubDeltaIntervalUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubDeltaIntervalUnits.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubDeltaIntervalUnits.setDescription("This object represents the units for csmScrubDeltaInterval.")


class _CsmScrubRetryInterval_Type(Unsigned32):
    """Custom type csmScrubRetryInterval based on Unsigned32"""
    defaultValue = 10


_CsmScrubRetryInterval_Type.__name__ = "Unsigned32"
_CsmScrubRetryInterval_Object = MibTableColumn
csmScrubRetryInterval = _CsmScrubRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 10),
    _CsmScrubRetryInterval_Type()
)
csmScrubRetryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubRetryInterval.setDescription("This object represents the amount of time a rate-adaptive scrub algorithm waits before increasing the csmScrubRunInterval.")


class _CsmScrubRetryIntervalUnits_Type(DisplayString):
    """Custom type csmScrubRetryIntervalUnits based on DisplayString"""
    defaultValue = OctetString("Minutes")


_CsmScrubRetryIntervalUnits_Type.__name__ = "DisplayString"
_CsmScrubRetryIntervalUnits_Object = MibTableColumn
csmScrubRetryIntervalUnits = _CsmScrubRetryIntervalUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 11),
    _CsmScrubRetryIntervalUnits_Type()
)
csmScrubRetryIntervalUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubRetryIntervalUnits.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubRetryIntervalUnits.setDescription("This object represents the units for csmScrubConfigRetryInterval.")
_CsmScrubCurrentInterval_Type = Unsigned32
_CsmScrubCurrentInterval_Object = MibTableColumn
csmScrubCurrentInterval = _CsmScrubCurrentInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 12),
    _CsmScrubCurrentInterval_Type()
)
csmScrubCurrentInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubCurrentInterval.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubCurrentInterval.setDescription("This object represents the current interval between which scrubs or SEU-mitigation runs. A value of 0 (zero) indicates that the scrubs or runs are back-to-back.")
_CsmScrubCurrentIntervalUnits_Type = DisplayString
_CsmScrubCurrentIntervalUnits_Object = MibTableColumn
csmScrubCurrentIntervalUnits = _CsmScrubCurrentIntervalUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 13),
    _CsmScrubCurrentIntervalUnits_Type()
)
csmScrubCurrentIntervalUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubCurrentIntervalUnits.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubCurrentIntervalUnits.setDescription("This object represents the units for csmScrubCurrentInterval.")


class _CsmScrubThresholdInterval_Type(Unsigned32):
    """Custom type csmScrubThresholdInterval based on Unsigned32"""
    defaultValue = 60


_CsmScrubThresholdInterval_Type.__name__ = "Unsigned32"
_CsmScrubThresholdInterval_Object = MibTableColumn
csmScrubThresholdInterval = _CsmScrubThresholdInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 14),
    _CsmScrubThresholdInterval_Type()
)
csmScrubThresholdInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubThresholdInterval.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubThresholdInterval.setDescription("This object represents the period of time that a rate-adaptive scrub algorithm will check for csmScrubThresholdErrorValue being exceeded. If the threshold is exceeded within this sliding time window, the scrub rate will increase.")


class _CsmScrubThresholdIntervalUnits_Type(DisplayString):
    """Custom type csmScrubThresholdIntervalUnits based on DisplayString"""
    defaultValue = OctetString("Minutes")


_CsmScrubThresholdIntervalUnits_Type.__name__ = "DisplayString"
_CsmScrubThresholdIntervalUnits_Object = MibTableColumn
csmScrubThresholdIntervalUnits = _CsmScrubThresholdIntervalUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 15),
    _CsmScrubThresholdIntervalUnits_Type()
)
csmScrubThresholdIntervalUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubThresholdIntervalUnits.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubThresholdIntervalUnits.setDescription("This object indicates the units for csmScrubConfigThresholdInterval.")


class _CsmScrubThresholdIntervalCount_Type(Unsigned32):
    """Custom type csmScrubThresholdIntervalCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CsmScrubThresholdIntervalCount_Type.__name__ = "Unsigned32"
_CsmScrubThresholdIntervalCount_Object = MibTableColumn
csmScrubThresholdIntervalCount = _CsmScrubThresholdIntervalCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 16),
    _CsmScrubThresholdIntervalCount_Type()
)
csmScrubThresholdIntervalCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubThresholdIntervalCount.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubThresholdIntervalCount.setDescription("This object represents the number of error interrupts received before a rate-adaptive scrub or SEU-mitigation algorithm decreases the scrub interval.")


class _CsmScrubThresholdErrorValue_Type(Unsigned32):
    """Custom type csmScrubThresholdErrorValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CsmScrubThresholdErrorValue_Type.__name__ = "Unsigned32"
_CsmScrubThresholdErrorValue_Object = MibTableColumn
csmScrubThresholdErrorValue = _CsmScrubThresholdErrorValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 17),
    _CsmScrubThresholdErrorValue_Type()
)
csmScrubThresholdErrorValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csmScrubThresholdErrorValue.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubThresholdErrorValue.setDescription("This object represents the error threshold above which, when it occurs during sliding window (csmScrubThresholdInterval), the scrub or SEU-mitigation rate will increase.")
_CsmScrubRunning_Type = TruthValue
_CsmScrubRunning_Object = MibTableColumn
csmScrubRunning = _CsmScrubRunning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 18),
    _CsmScrubRunning_Type()
)
csmScrubRunning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubRunning.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubRunning.setDescription("This object indicates whether the scrub or SEU algorithm is running or not. true : Algorithm is running. false : Algorithm is NOT running.")


class _CsmScrubStatus_Type(Integer32):
    """Custom type csmScrubStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("elevated", 1),
          ("decreased", 2),
          ("normal", 3))
    )


_CsmScrubStatus_Type.__name__ = "Integer32"
_CsmScrubStatus_Object = MibTableColumn
csmScrubStatus = _CsmScrubStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 19),
    _CsmScrubStatus_Type()
)
csmScrubStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubStatus.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubStatus.setDescription("This object indicates whether an adaptive scrub or SEU algorithm is performing scrubs more frequently (elevated) due most likely to more frequent SEUs or decreased due to less frequent SEUs, or at a normal rate.")
_CsmScrubLastRun_Type = DateAndTime
_CsmScrubLastRun_Object = MibTableColumn
csmScrubLastRun = _CsmScrubLastRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 20),
    _CsmScrubLastRun_Type()
)
csmScrubLastRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubLastRun.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubLastRun.setDescription("This object represents the date and time a scrub or SEU-mitigation algorithm last ran.")
_CsmScrubPassesCompleted_Type = Unsigned32
_CsmScrubPassesCompleted_Object = MibTableColumn
csmScrubPassesCompleted = _CsmScrubPassesCompleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 1, 1, 21),
    _CsmScrubPassesCompleted_Type()
)
csmScrubPassesCompleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubPassesCompleted.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubPassesCompleted.setDescription("This object represents the total number of scrub or SEU-mitigations runs since the last 'clear SEU counters' CLI (command line interace) command was issued.")
_CsmScrubErrorsTable_Object = MibTable
csmScrubErrorsTable = _CsmScrubErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2)
)
if mibBuilder.loadTexts:
    csmScrubErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsTable.setDescription("This table lists the errors and counts for the errors that the scrub algorithms are mitigating. All entries are added with the SEU subsystem is initialized.")
_CsmScrubErrorsEntry_Object = MibTableRow
csmScrubErrorsEntry = _CsmScrubErrorsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1)
)
csmScrubErrorsEntry.setIndexNames(
    (0, "CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsIndex"),
)
if mibBuilder.loadTexts:
    csmScrubErrorsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsEntry.setDescription("This object represents an entry in the csmScrubErrorsTable.")


class _CsmScrubErrorsIndex_Type(Unsigned32):
    """Custom type csmScrubErrorsIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CsmScrubErrorsIndex_Type.__name__ = "Unsigned32"
_CsmScrubErrorsIndex_Object = MibTableColumn
csmScrubErrorsIndex = _CsmScrubErrorsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 1),
    _CsmScrubErrorsIndex_Type()
)
csmScrubErrorsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csmScrubErrorsIndex.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsIndex.setDescription("This object uniquely identifies the csmScrubEntry.")
_CsmScrubErrorsEntPhysicalIndex_Type = EntPhysicalIndexOrZero
_CsmScrubErrorsEntPhysicalIndex_Object = MibTableColumn
csmScrubErrorsEntPhysicalIndex = _CsmScrubErrorsEntPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 2),
    _CsmScrubErrorsEntPhysicalIndex_Type()
)
csmScrubErrorsEntPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsEntPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsEntPhysicalIndex.setDescription("This object is represents the EntityPhysicalIndex (from the ENTITY-MIB) corresponding to the physical entity upon which the scrub or SEU-mitigation is being performed.")
_CsmScrubErrorsDescription_Type = DisplayString
_CsmScrubErrorsDescription_Object = MibTableColumn
csmScrubErrorsDescription = _CsmScrubErrorsDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 3),
    _CsmScrubErrorsDescription_Type()
)
csmScrubErrorsDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsDescription.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsDescription.setDescription("This object represents the error name and may include things such as DDR memory errors, cache errors, register errors, and other processor-specific register errors.")
_CsmScrubErrorsReference_Type = DisplayString
_CsmScrubErrorsReference_Object = MibTableColumn
csmScrubErrorsReference = _CsmScrubErrorsReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 4),
    _CsmScrubErrorsReference_Type()
)
csmScrubErrorsReference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsReference.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsReference.setDescription("This object provides a reference to a User's Manual entry, if one exists, for processor and other device-specific errors.")
_CsmScrubErrorsSingleBit_Type = Counter32
_CsmScrubErrorsSingleBit_Object = MibTableColumn
csmScrubErrorsSingleBit = _CsmScrubErrorsSingleBit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 5),
    _CsmScrubErrorsSingleBit_Type()
)
csmScrubErrorsSingleBit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsSingleBit.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsSingleBit.setDescription("This object counts the single-bit errors for the specific error type described by csmScrubErrorsDescription.")
_CsmScrubErrorsSingleBitInterrupts_Type = Counter32
_CsmScrubErrorsSingleBitInterrupts_Object = MibTableColumn
csmScrubErrorsSingleBitInterrupts = _CsmScrubErrorsSingleBitInterrupts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 6),
    _CsmScrubErrorsSingleBitInterrupts_Type()
)
csmScrubErrorsSingleBitInterrupts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsSingleBitInterrupts.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsSingleBitInterrupts.setDescription("This object counts number of interrupts thrown, if any, for single-bit errors that occurred for the specific error type described by csmScrubErrorsDescription.")
_CsmScrubErrorsMultibit_Type = Counter32
_CsmScrubErrorsMultibit_Object = MibTableColumn
csmScrubErrorsMultibit = _CsmScrubErrorsMultibit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 7),
    _CsmScrubErrorsMultibit_Type()
)
csmScrubErrorsMultibit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsMultibit.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsMultibit.setDescription("This object counts the multi-bit errors for the specific error type described by csmScrubErrorsDescription.")
_CsmScrubErrorsMultibitInterrupts_Type = Counter32
_CsmScrubErrorsMultibitInterrupts_Object = MibTableColumn
csmScrubErrorsMultibitInterrupts = _CsmScrubErrorsMultibitInterrupts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 2, 1, 8),
    _CsmScrubErrorsMultibitInterrupts_Type()
)
csmScrubErrorsMultibitInterrupts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmScrubErrorsMultibitInterrupts.setStatus("current")
if mibBuilder.loadTexts:
    csmScrubErrorsMultibitInterrupts.setDescription("This object counts number of interrupts thrown, if any, for multiple-bit errors that occurred for the specific error type described by csmScrubErrorsDescription.")


class _CsmSeuEventLogMaxEntries_Type(Unsigned32):
    """Custom type csmSeuEventLogMaxEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CsmSeuEventLogMaxEntries_Type.__name__ = "Unsigned32"
_CsmSeuEventLogMaxEntries_Object = MibScalar
csmSeuEventLogMaxEntries = _CsmSeuEventLogMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 3),
    _CsmSeuEventLogMaxEntries_Type()
)
csmSeuEventLogMaxEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmSeuEventLogMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogMaxEntries.setDescription("This object represents the maximum number of entries in the csmSeuEventLogTable.")
_CsmSeuEventLogTable_Object = MibTable
csmSeuEventLogTable = _CsmSeuEventLogTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4)
)
if mibBuilder.loadTexts:
    csmSeuEventLogTable.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogTable.setDescription("This table lists any special error and scrub or SEU-mitigation algorithm events that may have occurred and is limited to csmSeuEventLogMaxEntries. All entries are added with the SEU subsystem is initialized.")
_CsmSeuEventLogEntry_Object = MibTableRow
csmSeuEventLogEntry = _CsmSeuEventLogEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4, 1)
)
csmSeuEventLogEntry.setIndexNames(
    (0, "CISCO-SEU-MITIGATION-MIB", "csmSeuEventLogIndex"),
)
if mibBuilder.loadTexts:
    csmSeuEventLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogEntry.setDescription("This object represents an entry in the csmSeuEventLogTable.")
_CsmSeuEventLogIndex_Type = Unsigned32
_CsmSeuEventLogIndex_Object = MibTableColumn
csmSeuEventLogIndex = _CsmSeuEventLogIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4, 1, 1),
    _CsmSeuEventLogIndex_Type()
)
csmSeuEventLogIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csmSeuEventLogIndex.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogIndex.setDescription("This object uniquely identifies the csmScrubEventLogEntry.")


class _CsmSeuEventLogDescription_Type(DisplayString):
    """Custom type csmSeuEventLogDescription based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(64, 255),
    )


_CsmSeuEventLogDescription_Type.__name__ = "DisplayString"
_CsmSeuEventLogDescription_Object = MibTableColumn
csmSeuEventLogDescription = _CsmSeuEventLogDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4, 1, 2),
    _CsmSeuEventLogDescription_Type()
)
csmSeuEventLogDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmSeuEventLogDescription.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogDescription.setDescription("This object describes the event of interest.")
_CsmSeuEventLogReference_Type = DisplayString
_CsmSeuEventLogReference_Object = MibTableColumn
csmSeuEventLogReference = _CsmSeuEventLogReference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4, 1, 3),
    _CsmSeuEventLogReference_Type()
)
csmSeuEventLogReference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmSeuEventLogReference.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogReference.setDescription("This object provides a reference to a User's Manual entry, if one exists, that describes and provides more detail for the event of interest.")
_CsmSeuEventLogAddress_Type = DisplayString
_CsmSeuEventLogAddress_Object = MibTableColumn
csmSeuEventLogAddress = _CsmSeuEventLogAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4, 1, 4),
    _CsmSeuEventLogAddress_Type()
)
csmSeuEventLogAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmSeuEventLogAddress.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogAddress.setDescription("This object provides the hexadecimal address (if one exists) associated with the event that occurred.")
_CsmSeuEventLogTimeStamp_Type = DateAndTime
_CsmSeuEventLogTimeStamp_Object = MibTableColumn
csmSeuEventLogTimeStamp = _CsmSeuEventLogTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 1, 4, 1, 5),
    _CsmSeuEventLogTimeStamp_Type()
)
csmSeuEventLogTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csmSeuEventLogTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    csmSeuEventLogTimeStamp.setDescription("This object provides a date-and-time-stamp for the event that occurred.")
_CiscoSeuMitigationMIBConform_ObjectIdentity = ObjectIdentity
ciscoSeuMitigationMIBConform = _CiscoSeuMitigationMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 2)
)
_CiscoSeuMitigationMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSeuMitigationMIBCompliances = _CiscoSeuMitigationMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 2, 1)
)
_CiscoSeuMitigationMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSeuMitigationMIBGroups = _CiscoSeuMitigationMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 2, 2)
)

# Managed Objects groups

ciscoSeuMitigationMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 2, 2, 1)
)
ciscoSeuMitigationMIBMainObjectGroup.setObjects(
      *(("CISCO-SEU-MITIGATION-MIB", "csmScrubEntPhysicalIndex"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubAlgorithmEnabled"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubScrubName"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubRateAdaptive"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubRunInterval"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubRunIntervalUnits"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubDeltaInterval"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubDeltaIntervalUnits"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubRetryInterval"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubRetryIntervalUnits"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubThresholdInterval"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubThresholdIntervalUnits"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubCurrentInterval"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubCurrentIntervalUnits"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubThresholdIntervalCount"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubThresholdErrorValue"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubRunning"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubStatus"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubLastRun"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubPassesCompleted"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsEntPhysicalIndex"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsDescription"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsReference"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsSingleBit"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsSingleBitInterrupts"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsMultibit"),
        ("CISCO-SEU-MITIGATION-MIB", "csmScrubErrorsMultibitInterrupts"),
        ("CISCO-SEU-MITIGATION-MIB", "csmSeuEventLogMaxEntries"),
        ("CISCO-SEU-MITIGATION-MIB", "csmSeuEventLogDescription"),
        ("CISCO-SEU-MITIGATION-MIB", "csmSeuEventLogReference"),
        ("CISCO-SEU-MITIGATION-MIB", "csmSeuEventLogAddress"),
        ("CISCO-SEU-MITIGATION-MIB", "csmSeuEventLogTimeStamp"))
)
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIBMainObjectGroup.setDescription("This is the list of objects that are required for an agent to support the CISCO-SEU-MITIGATION-MIB.")


# Notification objects

csmSeuScrubAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 0, 1)
)
csmSeuScrubAlert.setObjects(
    ("CISCO-SEU-MITIGATION-MIB", "csmScrubStatus")
)
if mibBuilder.loadTexts:
    csmSeuScrubAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csmSeuScrubAlert.setDescription("Notifies NMS when the scrub rate or SEU-mitigation rate is elevated, decreased or returns to normal.")


# Notifications groups

ciscoSeuMitigationMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 2, 2, 2)
)
ciscoSeuMitigationMIBNotificationGroup.setObjects(
    ("CISCO-SEU-MITIGATION-MIB", "csmSeuScrubAlert")
)
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIBNotificationGroup.setDescription("This is the list of Notifications required for an agent to support the CISCO-SEU-MITIGATION-MIB.")


# Agent capabilities


# Module compliance

ciscoSeuMitigationMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 701, 2, 1, 1)
)
ciscoSeuMitigationMIBCompliance.setObjects(
      *(("CISCO-SEU-MITIGATION-MIB", "ciscoSeuMitigationMIBMainObjectGroup"),
        ("CISCO-SEU-MITIGATION-MIB", "ciscoSeuMitigationMIBNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSeuMitigationMIBCompliance.setDescription("This is the module-compliance containing default object groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SEU-MITIGATION-MIB",
    **{"ciscoSeuMitigationMIB": ciscoSeuMitigationMIB,
       "ciscoSeuMitigationMIBNotifs": ciscoSeuMitigationMIBNotifs,
       "csmSeuScrubAlert": csmSeuScrubAlert,
       "ciscoSeuMitigationMIBObjects": ciscoSeuMitigationMIBObjects,
       "csmScrubTable": csmScrubTable,
       "csmScrubEntry": csmScrubEntry,
       "csmScrubIndex": csmScrubIndex,
       "csmScrubEntPhysicalIndex": csmScrubEntPhysicalIndex,
       "csmScrubScrubName": csmScrubScrubName,
       "csmScrubRateAdaptive": csmScrubRateAdaptive,
       "csmScrubAlgorithmEnabled": csmScrubAlgorithmEnabled,
       "csmScrubRunInterval": csmScrubRunInterval,
       "csmScrubRunIntervalUnits": csmScrubRunIntervalUnits,
       "csmScrubDeltaInterval": csmScrubDeltaInterval,
       "csmScrubDeltaIntervalUnits": csmScrubDeltaIntervalUnits,
       "csmScrubRetryInterval": csmScrubRetryInterval,
       "csmScrubRetryIntervalUnits": csmScrubRetryIntervalUnits,
       "csmScrubCurrentInterval": csmScrubCurrentInterval,
       "csmScrubCurrentIntervalUnits": csmScrubCurrentIntervalUnits,
       "csmScrubThresholdInterval": csmScrubThresholdInterval,
       "csmScrubThresholdIntervalUnits": csmScrubThresholdIntervalUnits,
       "csmScrubThresholdIntervalCount": csmScrubThresholdIntervalCount,
       "csmScrubThresholdErrorValue": csmScrubThresholdErrorValue,
       "csmScrubRunning": csmScrubRunning,
       "csmScrubStatus": csmScrubStatus,
       "csmScrubLastRun": csmScrubLastRun,
       "csmScrubPassesCompleted": csmScrubPassesCompleted,
       "csmScrubErrorsTable": csmScrubErrorsTable,
       "csmScrubErrorsEntry": csmScrubErrorsEntry,
       "csmScrubErrorsIndex": csmScrubErrorsIndex,
       "csmScrubErrorsEntPhysicalIndex": csmScrubErrorsEntPhysicalIndex,
       "csmScrubErrorsDescription": csmScrubErrorsDescription,
       "csmScrubErrorsReference": csmScrubErrorsReference,
       "csmScrubErrorsSingleBit": csmScrubErrorsSingleBit,
       "csmScrubErrorsSingleBitInterrupts": csmScrubErrorsSingleBitInterrupts,
       "csmScrubErrorsMultibit": csmScrubErrorsMultibit,
       "csmScrubErrorsMultibitInterrupts": csmScrubErrorsMultibitInterrupts,
       "csmSeuEventLogMaxEntries": csmSeuEventLogMaxEntries,
       "csmSeuEventLogTable": csmSeuEventLogTable,
       "csmSeuEventLogEntry": csmSeuEventLogEntry,
       "csmSeuEventLogIndex": csmSeuEventLogIndex,
       "csmSeuEventLogDescription": csmSeuEventLogDescription,
       "csmSeuEventLogReference": csmSeuEventLogReference,
       "csmSeuEventLogAddress": csmSeuEventLogAddress,
       "csmSeuEventLogTimeStamp": csmSeuEventLogTimeStamp,
       "ciscoSeuMitigationMIBConform": ciscoSeuMitigationMIBConform,
       "ciscoSeuMitigationMIBCompliances": ciscoSeuMitigationMIBCompliances,
       "ciscoSeuMitigationMIBCompliance": ciscoSeuMitigationMIBCompliance,
       "ciscoSeuMitigationMIBGroups": ciscoSeuMitigationMIBGroups,
       "ciscoSeuMitigationMIBMainObjectGroup": ciscoSeuMitigationMIBMainObjectGroup,
       "ciscoSeuMitigationMIBNotificationGroup": ciscoSeuMitigationMIBNotificationGroup}
)

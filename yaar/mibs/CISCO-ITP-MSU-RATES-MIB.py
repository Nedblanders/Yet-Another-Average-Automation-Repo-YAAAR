# SNMP MIB module (CISCO-ITP-MSU-RATES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-MSU-RATES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:33 2026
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

(DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoItpMsuRatesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529)
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIB.setRevisions(
        ("2007-02-01 00:00",
         "2006-05-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIB.setLastUpdated("200702010000Z")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIB.setContactInfo("Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIB.setDescription("This MIB provides information used to manage the number of MTP3 MSUs transmitted and received per processor. Many of the higher level protocols require several MSUs per transaction. Traffic capacity planning is based on MSUs not transactions. This MIB will provide information to determine current traffic. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signalling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CimrMsuThreshold(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(100, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines a threshold used to monitor the rate of MSUs per second. The zero value is used to indicate that value has not been specified. It is important to note that the MSU thresholds should be based on processor type, routing protocols and system environments."


class CimrMsuRateState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("acceptable", 1),
          ("warning", 2),
          ("overloaded", 3))
    )

    if mibBuilder.loadTexts:
        description = "MSU Rate State: 'acceptable' - traffic for a specified direction is at the acceptable level. 'warning' - traffic for a specified direction is has reached or exceed warning level but is below the overloaded level. 'overloaded' - traffic for a specified direction has reached or exceeds overloaded level"


class CirbhMsuTrafficDirection(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("receive", 1),
          ("transmit", 2))
    )

    if mibBuilder.loadTexts:
        description = "Direction of traffic on an processor."


class CirbhMsuCurrentCount(TextualConvention, Gauge32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The value of this counter starts from zero and is increased when associated events occur, until and administrative operation in performed that requires the associated objects to be cleared."


# MIB Managed Objects in the order of their OIDs

_CiscoItpMsuRatesMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoItpMsuRatesMIBNotifs = _CiscoItpMsuRatesMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 0)
)
_CiscoItpMsuRatesMIBObjects_ObjectIdentity = ObjectIdentity
ciscoItpMsuRatesMIBObjects = _CiscoItpMsuRatesMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1)
)
_CimrScalars_ObjectIdentity = ObjectIdentity
cimrScalars = _CimrScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1)
)


class _CimrMsuRateSampleInterval_Type(Unsigned32):
    """Custom type cimrMsuRateSampleInterval based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CimrMsuRateSampleInterval_Type.__name__ = "Unsigned32"
_CimrMsuRateSampleInterval_Object = MibScalar
cimrMsuRateSampleInterval = _CimrMsuRateSampleInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1, 4),
    _CimrMsuRateSampleInterval_Type()
)
cimrMsuRateSampleInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuRateSampleInterval.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuRateSampleInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuRateSampleInterval.setDescription("The length of the interval used to calculate MSU rate.")


class _CimrMsuRateNotifyInterval_Type(Unsigned32):
    """Custom type cimrMsuRateNotifyInterval based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(60, 3600),
    )


_CimrMsuRateNotifyInterval_Type.__name__ = "Unsigned32"
_CimrMsuRateNotifyInterval_Object = MibScalar
cimrMsuRateNotifyInterval = _CimrMsuRateNotifyInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1, 5),
    _CimrMsuRateNotifyInterval_Type()
)
cimrMsuRateNotifyInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuRateNotifyInterval.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuRateNotifyInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuRateNotifyInterval.setDescription("The length of the interval used to suppress ciscoItpMsuRcvdRateState and ciscoItpMsuSentRateState notifications.")


class _CimrMsuRateNotifyEnable_Type(TruthValue):
    """Custom type cimrMsuRateNotifyEnable based on TruthValue"""
    defaultValue = 2


_CimrMsuRateNotifyEnable_Type.__name__ = "TruthValue"
_CimrMsuRateNotifyEnable_Object = MibScalar
cimrMsuRateNotifyEnable = _CimrMsuRateNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1, 6),
    _CimrMsuRateNotifyEnable_Type()
)
cimrMsuRateNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuRateNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuRateNotifyEnable.setDescription("The MSU rate notification truth value. This object controls the generation of ciscoItpMsuRcvdRateState and ciscoItpMsuSentRateState notifications. 'true' Indicates that the notification of MSU rates has been enabled. 'false' Indicates that the notification MSU rates has been disabled.")


class _CimrMsuRateAcceptableThreshold_Type(CimrMsuThreshold):
    """Custom type cimrMsuRateAcceptableThreshold based on CimrMsuThreshold"""
    defaultValue = 0


_CimrMsuRateAcceptableThreshold_Type.__name__ = "CimrMsuThreshold"
_CimrMsuRateAcceptableThreshold_Object = MibScalar
cimrMsuRateAcceptableThreshold = _CimrMsuRateAcceptableThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1, 7),
    _CimrMsuRateAcceptableThreshold_Type()
)
cimrMsuRateAcceptableThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuRateAcceptableThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuRateAcceptableThreshold.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuRateAcceptableThreshold.setDescription("This object is used to establish a default value for all instances of the cimrMsuProcAcceptableThreshold object in the cimrMsuProcTable table. The value for this object must be less than the values specified by cimrMsuRateWarningThreshold and cimrMsuRateOverloadedThreshold objects. All changes to this threshold will take effect at the end of the current interval.")


class _CimrMsuRateWarningThreshold_Type(CimrMsuThreshold):
    """Custom type cimrMsuRateWarningThreshold based on CimrMsuThreshold"""
    defaultValue = 0


_CimrMsuRateWarningThreshold_Type.__name__ = "CimrMsuThreshold"
_CimrMsuRateWarningThreshold_Object = MibScalar
cimrMsuRateWarningThreshold = _CimrMsuRateWarningThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1, 8),
    _CimrMsuRateWarningThreshold_Type()
)
cimrMsuRateWarningThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuRateWarningThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuRateWarningThreshold.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuRateWarningThreshold.setDescription("This object is used to establish a default value for all instances of the cimrMsuProcWarningThreshold object in the cimrMsuProcTable table. The value for this object must be less than the values specified by cimrMsuRateOverloadedThreshold and greater than cimrMsuRateAcceptableThreshold objects. All changes to this threshold will take effect at the end of the current interval.")


class _CimrMsuRateOverloadedThreshold_Type(CimrMsuThreshold):
    """Custom type cimrMsuRateOverloadedThreshold based on CimrMsuThreshold"""
    defaultValue = 0


_CimrMsuRateOverloadedThreshold_Type.__name__ = "CimrMsuThreshold"
_CimrMsuRateOverloadedThreshold_Object = MibScalar
cimrMsuRateOverloadedThreshold = _CimrMsuRateOverloadedThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 1, 9),
    _CimrMsuRateOverloadedThreshold_Type()
)
cimrMsuRateOverloadedThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuRateOverloadedThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuRateOverloadedThreshold.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuRateOverloadedThreshold.setDescription("This object is used to establish a default value for all instances of the cimrMsuProcOverloadedThreshold object in the cimrMsuProcTable table. The value for this object must be greater than the values specified by cimrMsuRateAcceptableThreshold and cimrMsuRateWarningThreshold objects. All changes to this threshold will take effect at the end of the current interval.")
_CimrTables_ObjectIdentity = ObjectIdentity
cimrTables = _CimrTables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2)
)
_CimrMsuProcTable_Object = MibTable
cimrMsuProcTable = _CimrMsuProcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cimrMsuProcTable.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcTable.setDescription("This table provides information associated with each processor. Thresholds are provided to control the behavior of the following objects from the cimrMsuTrafficTable table. -- cimrMsuTrafficRateState -- cimrMsuTrafficRate -- cimrMsuTrafficSize -- cimrMsuProcDurWarning -- cimrMsuProcDurOverloaded Any changes to these thresholds will cause a reset of measurements which is indicated by cimrMsuProcReset and cimrMsuProcResetTimestamp objects. Notifications thresholds. In order to generate notifications when MSU rate switch states the customer must define traffic levels using the following objects. When the global objects contain non-zero values they will act as defaults to all entries in table. global: - cimrMsuRateAcceptableThreshold - cimrMsuRateWarningThreshold - cimrMsuRateOverloadedThreshold Per processor: - cimrMsuProcAcceptableThreshold - cimrMsuProcWarningThreshold - cimrMsuProcOverloadedThreshold The global thresholds only apply when all of the threshold objects at instance level are set to zero. Set operations against thresholds must be performed as single operation. Calculation of cimrMsuTrafficRateState object is performed in the following manner to only report significant changes in traffic. In order to switch to a higher state the traffic rate must equal or exceed the next higher threshold. For example when current state is acceptable the traffic must equal or exceed value specified by warning-threshold to obtain warning state. In order to switch to a lower state the traffic rate must be less than the next lower threshold. For example when current state is overloaded the traffic must drop below warning-threshold to obtain warning state. Example: Acceptable-Threshold = 2000 Warning-Threshold = 2500 Overloaded-Threshold = 3000 Sample Rate Old State New State ------ ---- ---------- ---------- 1 2000 Acceptable Acceptable 2 2500 Acceptable Warning 3 2200 Warning Warning 4 2000 Warning Acceptable 5 3000 Acceptable Overloaded 5 1000 Overloaded Acceptable")
_CimrMsuProcEntry_Object = MibTableRow
cimrMsuProcEntry = _CimrMsuProcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1)
)
cimrMsuProcEntry.setIndexNames(
    (0, "CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcIndex"),
)
if mibBuilder.loadTexts:
    cimrMsuProcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcEntry.setDescription("Each entry represents a processor and is updated at end of interval specified by the cimrMsuRateSampleInterval object.")


class _CimrMsuProcIndex_Type(Unsigned32):
    """Custom type cimrMsuProcIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CimrMsuProcIndex_Type.__name__ = "Unsigned32"
_CimrMsuProcIndex_Object = MibTableColumn
cimrMsuProcIndex = _CimrMsuProcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 1),
    _CimrMsuProcIndex_Type()
)
cimrMsuProcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cimrMsuProcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcIndex.setDescription("An index that uniquely represents a processor. This index is assigned arbitrarily by the engine and is not saved over reboots.")
_CimrMsuProcPhysicalIndex_Type = EntPhysicalIndexOrZero
_CimrMsuProcPhysicalIndex_Object = MibTableColumn
cimrMsuProcPhysicalIndex = _CimrMsuProcPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 2),
    _CimrMsuProcPhysicalIndex_Type()
)
cimrMsuProcPhysicalIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuProcPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcPhysicalIndex.setDescription("The entPhysicalIndex of the physical entity for which the MSU measurements in this entry are maintained. The exact type of this entity is described by its entPhysicalVendorType value.")


class _CimrMsuProcAcceptableThreshold_Type(CimrMsuThreshold):
    """Custom type cimrMsuProcAcceptableThreshold based on CimrMsuThreshold"""
    defaultValue = 0


_CimrMsuProcAcceptableThreshold_Type.__name__ = "CimrMsuThreshold"
_CimrMsuProcAcceptableThreshold_Object = MibTableColumn
cimrMsuProcAcceptableThreshold = _CimrMsuProcAcceptableThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 3),
    _CimrMsuProcAcceptableThreshold_Type()
)
cimrMsuProcAcceptableThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuProcAcceptableThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcAcceptableThreshold.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuProcAcceptableThreshold.setDescription("This object is used to specify a level of traffic below which the traffic is considered to be acceptable. All changes to this threshold will take effect at the end of the current interval. The value for this object must be less than the values specified by cimrMsuProcWarningThreshold and cimrMsuProcOverloadedThreshold objects.")


class _CimrMsuProcWarningThreshold_Type(CimrMsuThreshold):
    """Custom type cimrMsuProcWarningThreshold based on CimrMsuThreshold"""
    defaultValue = 0


_CimrMsuProcWarningThreshold_Type.__name__ = "CimrMsuThreshold"
_CimrMsuProcWarningThreshold_Object = MibTableColumn
cimrMsuProcWarningThreshold = _CimrMsuProcWarningThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 4),
    _CimrMsuProcWarningThreshold_Type()
)
cimrMsuProcWarningThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuProcWarningThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcWarningThreshold.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuProcWarningThreshold.setDescription("This object is used to specify a level of traffic that indicates a rate that is above acceptable level, but is below level that impacts routing of MSUs. All changes to this threshold will take effect at the end of the current interval. The value for this object must be greater than the values specified by cimrMsuProcAcceptableThreshold and less than cimrMsuProcOverloadedThreshold objects.")


class _CimrMsuProcOverloadedThreshold_Type(CimrMsuThreshold):
    """Custom type cimrMsuProcOverloadedThreshold based on CimrMsuThreshold"""
    defaultValue = 0


_CimrMsuProcOverloadedThreshold_Type.__name__ = "CimrMsuThreshold"
_CimrMsuProcOverloadedThreshold_Object = MibTableColumn
cimrMsuProcOverloadedThreshold = _CimrMsuProcOverloadedThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 5),
    _CimrMsuProcOverloadedThreshold_Type()
)
cimrMsuProcOverloadedThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuProcOverloadedThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcOverloadedThreshold.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuProcOverloadedThreshold.setDescription("This object is used to specify a level of traffic that indicates a rate that may impact routing of MSUs. All changes to this threshold will take effect at the end of the current interval. The value for this object must be greater than the value specified for cimrMsuProcAcceptableThreshold and cimrMsuProcWarningThreshold objects.")
_CimrMsuProcReset_Type = TruthValue
_CimrMsuProcReset_Object = MibTableColumn
cimrMsuProcReset = _CimrMsuProcReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 6),
    _CimrMsuProcReset_Type()
)
cimrMsuProcReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cimrMsuProcReset.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcReset.setDescription("This object object always returns the 'false' value. Setting the object to 'true' resets the following objects. cimrMsuProcDurWarning cimrMsuProcDurOverloaded cimrMsuTrafficMaxRate cimrMsuTrafficMaxRateTimestamp cimrMsuDist000to009Seconds cimrMsuDist010to019Seconds cimrMsuDist020to029Seconds cimrMsuDist030to039Seconds cimrMsuDist040to049Seconds cimrMsuDist050to059Seconds cimrMsuDist060to069Seconds cimrMsuDist070to079Seconds cimrMsuDist080to089Seconds cimrMsuDist090orAbove In addition, the cimrMsuRateResetTimestamp is set to the current sysUpTime.")
_CimrMsuProcResetTimestamp_Type = TimeStamp
_CimrMsuProcResetTimestamp_Object = MibTableColumn
cimrMsuProcResetTimestamp = _CimrMsuProcResetTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 7),
    _CimrMsuProcResetTimestamp_Type()
)
cimrMsuProcResetTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuProcResetTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcResetTimestamp.setDescription("The value of sysUpTime when the measurements were reset by setting the cimrMsuProcReset object or by changing any of the following objects. cimrMsuRateSampleInterval cimrMsuRateAcceptableThreshold, cimrMsuRateWarningThreshold, cimrMsuRateOverloadedThreshold cimrMsuProcAcceptableThreshold cimrMsuProcWarningThreshold cimrMsuProcOverloadedThreshold This object will default to the time when instance was created.")
_CimrMsuProcSlotNumber_Type = Integer32
_CimrMsuProcSlotNumber_Object = MibTableColumn
cimrMsuProcSlotNumber = _CimrMsuProcSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 8),
    _CimrMsuProcSlotNumber_Type()
)
cimrMsuProcSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuProcSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcSlotNumber.setDescription("The number of slot contain processor and will be set to zero when platform does not support processsors in multiple slots.")
_CimrMsuProcBayNumber_Type = Integer32
_CimrMsuProcBayNumber_Object = MibTableColumn
cimrMsuProcBayNumber = _CimrMsuProcBayNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 1, 1, 9),
    _CimrMsuProcBayNumber_Type()
)
cimrMsuProcBayNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuProcBayNumber.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuProcBayNumber.setDescription("The number of bay contain processor and will be set to zero when platform does not support processsors in multiple bays.")
_CimrMsuTrafficTable_Object = MibTable
cimrMsuTrafficTable = _CimrMsuTrafficTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cimrMsuTrafficTable.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficTable.setDescription("This table provides information on the traffic in MUS for each processor in both directions. Any MSU in which a processor is involved will be counted. Here are some examples of how MSUs would be counted. Traditional SS7 Links: MSU is received on Line card 1 that supports SS7 link and MSU is routed directly to line card 2 that supports output link. Line card 1 processor information will be updated to indicate it received MSU and line card 2 processor information will be updated to indicate it sent MSU. IP/SCTP based SS7 Links: IP based SS7 Links can be terminated on linecard or owned by the main processor. When SS7 link is terminated on main processor only the main processor information will be updated. The line card processor that owns the IP interface will be involved but will not be included in measurements. When the SS7 link is terminated on line card its processor information will be updated. It is important to note that packets exchanged for SCTP associations are different from SS7 MSUs. More than one SS7 MSU can be transmitted in a single IP packet. Also, the SCTP association exchanges control packets that are not counted as SS7 MSUs.")
_CimrMsuTrafficEntry_Object = MibTableRow
cimrMsuTrafficEntry = _CimrMsuTrafficEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1)
)
cimrMsuTrafficEntry.setIndexNames(
    (0, "CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcIndex"),
    (0, "CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficDirection"),
)
if mibBuilder.loadTexts:
    cimrMsuTrafficEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficEntry.setDescription("Each entry represents a processor traffic in a particular direction and is updated at end of interval specified by the cimrMsuRateSampleInterval object.")
_CimrMsuTrafficDirection_Type = CirbhMsuTrafficDirection
_CimrMsuTrafficDirection_Object = MibTableColumn
cimrMsuTrafficDirection = _CimrMsuTrafficDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 1),
    _CimrMsuTrafficDirection_Type()
)
cimrMsuTrafficDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cimrMsuTrafficDirection.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficDirection.setDescription("The direction of traffic on a processor.")
_CimrMsuTrafficRateState_Type = CimrMsuRateState
_CimrMsuTrafficRateState_Object = MibTableColumn
cimrMsuTrafficRateState = _CimrMsuTrafficRateState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 2),
    _CimrMsuTrafficRateState_Type()
)
cimrMsuTrafficRateState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficRateState.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficRateState.setDescription("The state of traffic load for a particular direction and is calculated using the following objects. - cimrMsuTrafficRcvdRate - cimrMsuRateAcceptableThreshold - cimrMsuRateWarningThreshold - cimrMsuRateOverloadedThreshold - cimrMsuTrafficAcceptableThreshold - cimrMsuTrafficWarningThreshold - cimrMsuTrafficOverloadedThreshold")
_CimrMsuTrafficRate_Type = Gauge32
_CimrMsuTrafficRate_Object = MibTableColumn
cimrMsuTrafficRate = _CimrMsuTrafficRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 3),
    _CimrMsuTrafficRate_Type()
)
cimrMsuTrafficRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficRate.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficRate.setUnits("MSUs per seconds")
if mibBuilder.loadTexts:
    cimrMsuTrafficRate.setDescription("Rate of MSUs over the interval specified by the cimrMsuRateSampleInterval object.")
_CimrMsuTrafficSize_Type = Gauge32
_CimrMsuTrafficSize_Object = MibTableColumn
cimrMsuTrafficSize = _CimrMsuTrafficSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 4),
    _CimrMsuTrafficSize_Type()
)
cimrMsuTrafficSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficSize.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficSize.setUnits("Average bytes per MSU")
if mibBuilder.loadTexts:
    cimrMsuTrafficSize.setDescription("The average size of MSU over the interval specified by the cimrMsuRateSampleInterval object.")
_CimrMsuTrafficDurWarning_Type = CirbhMsuCurrentCount
_CimrMsuTrafficDurWarning_Object = MibTableColumn
cimrMsuTrafficDurWarning = _CimrMsuTrafficDurWarning_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 5),
    _CimrMsuTrafficDurWarning_Type()
)
cimrMsuTrafficDurWarning.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficDurWarning.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficDurWarning.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuTrafficDurWarning.setDescription("The number of seconds the cimrMsuTrafficRateState was in the 'warning' state.")
_CimrMsuTrafficDurOverloaded_Type = CirbhMsuCurrentCount
_CimrMsuTrafficDurOverloaded_Object = MibTableColumn
cimrMsuTrafficDurOverloaded = _CimrMsuTrafficDurOverloaded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 6),
    _CimrMsuTrafficDurOverloaded_Type()
)
cimrMsuTrafficDurOverloaded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficDurOverloaded.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficDurOverloaded.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuTrafficDurOverloaded.setDescription("The number of seconds the cimrMsuTrafficRateState was in the 'overloaded' state.")
_CimrMsuTrafficMaxRate_Type = Gauge32
_CimrMsuTrafficMaxRate_Object = MibTableColumn
cimrMsuTrafficMaxRate = _CimrMsuTrafficMaxRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 7),
    _CimrMsuTrafficMaxRate_Type()
)
cimrMsuTrafficMaxRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficMaxRate.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cimrMsuTrafficMaxRate.setDescription("Maximum value for the cimrMsuTrafficRate object since Setting this object to zero will clear the cimrMsuTrafficMaxTimestamp until the need next interval information is collected.")
_CimrMsuTrafficMaxTimestamp_Type = TimeStamp
_CimrMsuTrafficMaxTimestamp_Object = MibTableColumn
cimrMsuTrafficMaxTimestamp = _CimrMsuTrafficMaxTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 8),
    _CimrMsuTrafficMaxTimestamp_Type()
)
cimrMsuTrafficMaxTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficMaxTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficMaxTimestamp.setDescription("Time and date when cimrMsuTrafficMaxRate was last set or zero when object was cleared.")
_CimrMsuTrafficMSUs_Type = Counter32
_CimrMsuTrafficMSUs_Object = MibTableColumn
cimrMsuTrafficMSUs = _CimrMsuTrafficMSUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 2, 1, 9),
    _CimrMsuTrafficMSUs_Type()
)
cimrMsuTrafficMSUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuTrafficMSUs.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuTrafficMSUs.setDescription("The total number of MSU handled by this processor.")
_CimrMsuDistTable_Object = MibTable
cimrMsuDistTable = _CimrMsuDistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cimrMsuDistTable.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDistTable.setDescription("This table provides distribution of MSU rates per processor in both the transmit and receive directions. The MSU rates are converted into percentages by the current overloaded-threshold by the following formula: (MSU-Rate * 100)/overloaded-threshold Any value over 100 is placed in 90 to 100 range. Any changes to the following thresholds or setting cimrMsuProcReset object to 'true' will cause information in table to be reset. global: - cimrMsuRateAcceptableThreshold - cimrMsuRateWarningThreshold - cimrMsuRateOverloadedThreshold Per processor: - cimrMsuProcAcceptableThreshold - cimrMsuProcWarningThreshold - cimrMsuProcOverloadedThreshold In order for this table to contain data either the cimrMsuRateOverloadedThreshold or cimrMsuProcOverloadedThreshold must be set to non-zero value. If both objects are zero then data is not collected for this table.")
_CimrMsuDistEntry_Object = MibTableRow
cimrMsuDistEntry = _CimrMsuDistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1)
)
cimrMsuDistEntry.setIndexNames(
    (0, "CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcIndex"),
    (0, "CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficDirection"),
)
if mibBuilder.loadTexts:
    cimrMsuDistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDistEntry.setDescription("Each entry represents a processor and is updated at end of interval specified by the cimrMsuRateSampleInterval object.")
_CimrMsuDist000to009Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist000to009Seconds_Object = MibTableColumn
cimrMsuDist000to009Seconds = _CimrMsuDist000to009Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 1),
    _CimrMsuDist000to009Seconds_Type()
)
cimrMsuDist000to009Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist000to009Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist000to009Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist000to009Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 0 to 9 percent of the current overloaded-threshold value.")
_CimrMsuDist010to019Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist010to019Seconds_Object = MibTableColumn
cimrMsuDist010to019Seconds = _CimrMsuDist010to019Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 2),
    _CimrMsuDist010to019Seconds_Type()
)
cimrMsuDist010to019Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist010to019Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist010to019Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist010to019Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 10 to 19 percent of the current overloaded-threshold value.")
_CimrMsuDist020to029Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist020to029Seconds_Object = MibTableColumn
cimrMsuDist020to029Seconds = _CimrMsuDist020to029Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 3),
    _CimrMsuDist020to029Seconds_Type()
)
cimrMsuDist020to029Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist020to029Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist020to029Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist020to029Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 20 to 29 percent of the current overloaded-threshold value.")
_CimrMsuDist030to039Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist030to039Seconds_Object = MibTableColumn
cimrMsuDist030to039Seconds = _CimrMsuDist030to039Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 4),
    _CimrMsuDist030to039Seconds_Type()
)
cimrMsuDist030to039Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist030to039Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist030to039Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist030to039Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 30 to 39 percent of the current overloaded-threshold value.")
_CimrMsuDist040to049Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist040to049Seconds_Object = MibTableColumn
cimrMsuDist040to049Seconds = _CimrMsuDist040to049Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 5),
    _CimrMsuDist040to049Seconds_Type()
)
cimrMsuDist040to049Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist040to049Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist040to049Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist040to049Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 40 to 49 percent of the current overloaded-threshold value.")
_CimrMsuDist050to059Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist050to059Seconds_Object = MibTableColumn
cimrMsuDist050to059Seconds = _CimrMsuDist050to059Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 6),
    _CimrMsuDist050to059Seconds_Type()
)
cimrMsuDist050to059Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist050to059Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist050to059Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist050to059Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 50 to 59 percent of the current overloaded-threshold value.")
_CimrMsuDist060to069Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist060to069Seconds_Object = MibTableColumn
cimrMsuDist060to069Seconds = _CimrMsuDist060to069Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 7),
    _CimrMsuDist060to069Seconds_Type()
)
cimrMsuDist060to069Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist060to069Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist060to069Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist060to069Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 60 to 69 percent of the current overloaded-threshold value.")
_CimrMsuDist070to079Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist070to079Seconds_Object = MibTableColumn
cimrMsuDist070to079Seconds = _CimrMsuDist070to079Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 8),
    _CimrMsuDist070to079Seconds_Type()
)
cimrMsuDist070to079Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist070to079Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist070to079Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist070to079Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 70 to 79 percent of the current overloaded-threshold value.")
_CimrMsuDist080to089Seconds_Type = CirbhMsuCurrentCount
_CimrMsuDist080to089Seconds_Object = MibTableColumn
cimrMsuDist080to089Seconds = _CimrMsuDist080to089Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 9),
    _CimrMsuDist080to089Seconds_Type()
)
cimrMsuDist080to089Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist080to089Seconds.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist080to089Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist080to089Seconds.setDescription("The total number of seconds during which the MSU rate for this processor was from 80 to 89 percent of the current overloaded-threshold value.")
_CimrMsuDist090orAbove_Type = CirbhMsuCurrentCount
_CimrMsuDist090orAbove_Object = MibTableColumn
cimrMsuDist090orAbove = _CimrMsuDist090orAbove_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 1, 2, 3, 1, 10),
    _CimrMsuDist090orAbove_Type()
)
cimrMsuDist090orAbove.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cimrMsuDist090orAbove.setStatus("current")
if mibBuilder.loadTexts:
    cimrMsuDist090orAbove.setUnits("seconds")
if mibBuilder.loadTexts:
    cimrMsuDist090orAbove.setDescription("The total number of seconds during which the MSU rate for this processor was above 90 percent of the current overloaded-threshold value.")
_CiscoItpMsuRatesMIBConform_ObjectIdentity = ObjectIdentity
ciscoItpMsuRatesMIBConform = _CiscoItpMsuRatesMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2)
)
_CiscoItpMsuRatesMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoItpMsuRatesMIBCompliances = _CiscoItpMsuRatesMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 1)
)
_CiscoItpMsuRatesMIBGroups_ObjectIdentity = ObjectIdentity
ciscoItpMsuRatesMIBGroups = _CiscoItpMsuRatesMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 2)
)

# Managed Objects groups

ciscoItpMsuRatesScalarsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 2, 1)
)
ciscoItpMsuRatesScalarsGroup.setObjects(
      *(("CISCO-ITP-MSU-RATES-MIB", "cimrMsuRateSampleInterval"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuRateNotifyInterval"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuRateNotifyEnable"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuRateAcceptableThreshold"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuRateWarningThreshold"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuRateOverloadedThreshold"))
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesScalarsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesScalarsGroup.setDescription("Objects used control collection MSU rates.")

ciscoItpMsuRatesObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 2, 2)
)
ciscoItpMsuRatesObjects.setObjects(
      *(("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcPhysicalIndex"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcAcceptableThreshold"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcWarningThreshold"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcOverloadedThreshold"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcReset"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcResetTimestamp"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcSlotNumber"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuProcBayNumber"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficRateState"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficRate"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficSize"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficDurWarning"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficDurOverloaded"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficMaxRate"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficMaxTimestamp"))
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesObjects.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesObjects.setDescription("ITP MSU rates object group.")

ciscoItpMsuDistObjects = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 2, 3)
)
ciscoItpMsuDistObjects.setObjects(
      *(("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist000to009Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist010to019Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist020to029Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist030to039Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist040to049Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist050to059Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist060to069Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist070to079Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist080to089Seconds"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuDist090orAbove"))
)
if mibBuilder.loadTexts:
    ciscoItpMsuDistObjects.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpMsuDistObjects.setDescription("ITP MSU distribution object group.")

ciscoItpMsuRatesObjectsRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 2, 5)
)
ciscoItpMsuRatesObjectsRev1.setObjects(
    ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficMSUs")
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesObjectsRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpMsuRatesObjectsRev1.setDescription("ITP total MSU handled by processor.")


# Notification objects

ciscoItpMsuRateState = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 0, 1)
)
ciscoItpMsuRateState.setObjects(
      *(("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficRateState"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficRate"),
        ("CISCO-ITP-MSU-RATES-MIB", "cimrMsuTrafficSize"))
)
if mibBuilder.loadTexts:
    ciscoItpMsuRateState.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuRateState.setDescription("This notification is generated once for the interval specified by the cimrMsuRateNotifyInterval object when the cimrMsuTrafficRateState object has the following state transitions. 'acceptable' -> 'warning' 'acceptable' -> 'overloaded' 'warning' -> 'overloaded' At the end of the interval specified by the cimrMsuRateNotifyInterval object another notification will be generated if the current state is different from state sent in last notification even if the state transition is not one of the above transitions. When the cimrMsuRateNotifyInterval is set to zero all state changes will generate notifications.")


# Notifications groups

ciscoItpMsuRatesNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 2, 4)
)
ciscoItpMsuRatesNotifyGroup.setObjects(
    ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRateState")
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuRatesNotifyGroup.setDescription("ITP MSU state notification group.")


# Agent capabilities


# Module compliance

ciscoItpMsuRatesMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 1, 1)
)
ciscoItpMsuRatesMIBCompliance.setObjects(
      *(("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesScalarsGroup"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesObjects"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuDistObjects"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesNotifyGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ITP-MSU-RATES-MIB.my MIB")

ciscoItpMsuRatesMIBCompliancesRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 529, 2, 1, 2)
)
ciscoItpMsuRatesMIBCompliancesRev1.setObjects(
      *(("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesScalarsGroup"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesObjects"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuDistObjects"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesNotifyGroup"),
        ("CISCO-ITP-MSU-RATES-MIB", "ciscoItpMsuRatesObjectsRev1"))
)
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIBCompliancesRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMsuRatesMIBCompliancesRev1.setDescription("The compliance statement for entities which implement the CISCO-ITP-MSU-RATES-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-MSU-RATES-MIB",
    **{"CimrMsuThreshold": CimrMsuThreshold,
       "CimrMsuRateState": CimrMsuRateState,
       "CirbhMsuTrafficDirection": CirbhMsuTrafficDirection,
       "CirbhMsuCurrentCount": CirbhMsuCurrentCount,
       "ciscoItpMsuRatesMIB": ciscoItpMsuRatesMIB,
       "ciscoItpMsuRatesMIBNotifs": ciscoItpMsuRatesMIBNotifs,
       "ciscoItpMsuRateState": ciscoItpMsuRateState,
       "ciscoItpMsuRatesMIBObjects": ciscoItpMsuRatesMIBObjects,
       "cimrScalars": cimrScalars,
       "cimrMsuRateSampleInterval": cimrMsuRateSampleInterval,
       "cimrMsuRateNotifyInterval": cimrMsuRateNotifyInterval,
       "cimrMsuRateNotifyEnable": cimrMsuRateNotifyEnable,
       "cimrMsuRateAcceptableThreshold": cimrMsuRateAcceptableThreshold,
       "cimrMsuRateWarningThreshold": cimrMsuRateWarningThreshold,
       "cimrMsuRateOverloadedThreshold": cimrMsuRateOverloadedThreshold,
       "cimrTables": cimrTables,
       "cimrMsuProcTable": cimrMsuProcTable,
       "cimrMsuProcEntry": cimrMsuProcEntry,
       "cimrMsuProcIndex": cimrMsuProcIndex,
       "cimrMsuProcPhysicalIndex": cimrMsuProcPhysicalIndex,
       "cimrMsuProcAcceptableThreshold": cimrMsuProcAcceptableThreshold,
       "cimrMsuProcWarningThreshold": cimrMsuProcWarningThreshold,
       "cimrMsuProcOverloadedThreshold": cimrMsuProcOverloadedThreshold,
       "cimrMsuProcReset": cimrMsuProcReset,
       "cimrMsuProcResetTimestamp": cimrMsuProcResetTimestamp,
       "cimrMsuProcSlotNumber": cimrMsuProcSlotNumber,
       "cimrMsuProcBayNumber": cimrMsuProcBayNumber,
       "cimrMsuTrafficTable": cimrMsuTrafficTable,
       "cimrMsuTrafficEntry": cimrMsuTrafficEntry,
       "cimrMsuTrafficDirection": cimrMsuTrafficDirection,
       "cimrMsuTrafficRateState": cimrMsuTrafficRateState,
       "cimrMsuTrafficRate": cimrMsuTrafficRate,
       "cimrMsuTrafficSize": cimrMsuTrafficSize,
       "cimrMsuTrafficDurWarning": cimrMsuTrafficDurWarning,
       "cimrMsuTrafficDurOverloaded": cimrMsuTrafficDurOverloaded,
       "cimrMsuTrafficMaxRate": cimrMsuTrafficMaxRate,
       "cimrMsuTrafficMaxTimestamp": cimrMsuTrafficMaxTimestamp,
       "cimrMsuTrafficMSUs": cimrMsuTrafficMSUs,
       "cimrMsuDistTable": cimrMsuDistTable,
       "cimrMsuDistEntry": cimrMsuDistEntry,
       "cimrMsuDist000to009Seconds": cimrMsuDist000to009Seconds,
       "cimrMsuDist010to019Seconds": cimrMsuDist010to019Seconds,
       "cimrMsuDist020to029Seconds": cimrMsuDist020to029Seconds,
       "cimrMsuDist030to039Seconds": cimrMsuDist030to039Seconds,
       "cimrMsuDist040to049Seconds": cimrMsuDist040to049Seconds,
       "cimrMsuDist050to059Seconds": cimrMsuDist050to059Seconds,
       "cimrMsuDist060to069Seconds": cimrMsuDist060to069Seconds,
       "cimrMsuDist070to079Seconds": cimrMsuDist070to079Seconds,
       "cimrMsuDist080to089Seconds": cimrMsuDist080to089Seconds,
       "cimrMsuDist090orAbove": cimrMsuDist090orAbove,
       "ciscoItpMsuRatesMIBConform": ciscoItpMsuRatesMIBConform,
       "ciscoItpMsuRatesMIBCompliances": ciscoItpMsuRatesMIBCompliances,
       "ciscoItpMsuRatesMIBCompliance": ciscoItpMsuRatesMIBCompliance,
       "ciscoItpMsuRatesMIBCompliancesRev1": ciscoItpMsuRatesMIBCompliancesRev1,
       "ciscoItpMsuRatesMIBGroups": ciscoItpMsuRatesMIBGroups,
       "ciscoItpMsuRatesScalarsGroup": ciscoItpMsuRatesScalarsGroup,
       "ciscoItpMsuRatesObjects": ciscoItpMsuRatesObjects,
       "ciscoItpMsuDistObjects": ciscoItpMsuDistObjects,
       "ciscoItpMsuRatesNotifyGroup": ciscoItpMsuRatesNotifyGroup,
       "ciscoItpMsuRatesObjectsRev1": ciscoItpMsuRatesObjectsRev1}
)

# SNMP MIB module (CISCO-CABLE-IRON-BUS-STAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-IRON-BUS-STAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:50 2026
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

(NonZeroPercent,) = mibBuilder.importSymbols(
    "CISCO-CABLE-ADMISSION-CTRL-MIB",
    "NonZeroPercent")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCableIronBusStatMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 821)
)
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIB.setRevisions(
        ("2014-08-14 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIB.setLastUpdated("201408140000Z")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIB.setDescription("This is the MIB module for Cable Iron Bus Statistics for DOCSIS-compliant Cable Modem Termination Systems (CMTS). The Statistics of Iron Bus is a software/hardware feature provided in the CMTS so that the CMTS can count statistics of bandwidth usage of Iron Bus when traffic through it. The purpose of cable Iron Bus statistics is to monitor the bandwidth usage of Iron Bus , which CMTS can report warning message when the traffic throughput on Iron Bus overlap the threshold configured. The statistics of Iron Bus also monitor the traffic throughput statistics both ingress and outband Iron Bus with units bytes and packets per second. The statistics of Iron Bus can also configure the threshold and message interval to CMTS.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCableIronBusStatMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCableIronBusStatMIBNotifs = _CiscoCableIronBusStatMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 0)
)
_CiscoCableIronBusStatMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableIronBusStatMIBObjects = _CiscoCableIronBusStatMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1)
)
_CiscoCableIronBusStatTable_Object = MibTable
ciscoCableIronBusStatTable = _CiscoCableIronBusStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTable.setDescription("This table abstracts a sparse matrix of Bandwidth resource utilization thresholds to be monitored by Iron Bus Statistics. The ciscoCableIronBusStatIndex uniquely identifies the physical entity with a set of Iron Bus bandwidth resource utilization thresholds being associated.The physical entities is for Jacket Card slot Number.The agent creates/destroys/modifies an entry whenever the local console affects this configuration.The management application may create/destroy/modify an entry. This entry will exist by default since the Iron Bus Statistics has 90% and 2 minutes configuration by default.")
_CiscoCableIronBusStatEntry_Object = MibTableRow
ciscoCableIronBusStatEntry = _CiscoCableIronBusStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1)
)
ciscoCableIronBusStatEntry.setIndexNames(
    (0, "CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatIndex"),
)
if mibBuilder.loadTexts:
    ciscoCableIronBusStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatEntry.setDescription("An entry (conceptual row) in the cableIronBusStatTable.")
_CiscoCableIronBusStatIndex_Type = Integer32
_CiscoCableIronBusStatIndex_Object = MibTableColumn
ciscoCableIronBusStatIndex = _CiscoCableIronBusStatIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 1),
    _CiscoCableIronBusStatIndex_Type()
)
ciscoCableIronBusStatIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatIndex.setDescription("This object defines the index of this entry , which should be the slot number of SIP card in CMTS, only support 1,3 currently.")


class _CiscoCableIronBusStatFibBandwidth_Type(NonZeroPercent):
    """Custom type ciscoCableIronBusStatFibBandwidth based on NonZeroPercent"""
    subtypeSpec = NonZeroPercent.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoCableIronBusStatFibBandwidth_Type.__name__ = "NonZeroPercent"
_CiscoCableIronBusStatFibBandwidth_Object = MibTableColumn
ciscoCableIronBusStatFibBandwidth = _CiscoCableIronBusStatFibBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 2),
    _CiscoCableIronBusStatFibBandwidth_Type()
)
ciscoCableIronBusStatFibBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibBandwidth.setDescription("This object specifies Iron Bus Fib bandwidth(From Iron Bus) thresholds currently in CMTS being monitored.")


class _CiscoCableIronBusStatTibBandwidth_Type(NonZeroPercent):
    """Custom type ciscoCableIronBusStatTibBandwidth based on NonZeroPercent"""
    subtypeSpec = NonZeroPercent.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoCableIronBusStatTibBandwidth_Type.__name__ = "NonZeroPercent"
_CiscoCableIronBusStatTibBandwidth_Object = MibTableColumn
ciscoCableIronBusStatTibBandwidth = _CiscoCableIronBusStatTibBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 3),
    _CiscoCableIronBusStatTibBandwidth_Type()
)
ciscoCableIronBusStatTibBandwidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibBandwidth.setDescription("This object specifies Iron Bus Tib bandwidth(To Iron Bus) thresholds currently in CMTS being monitored.")


class _CiscoCableIronBusStatMessageIntervalCurrent_Type(Integer32):
    """Custom type ciscoCableIronBusStatMessageIntervalCurrent based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CiscoCableIronBusStatMessageIntervalCurrent_Type.__name__ = "Integer32"
_CiscoCableIronBusStatMessageIntervalCurrent_Object = MibTableColumn
ciscoCableIronBusStatMessageIntervalCurrent = _CiscoCableIronBusStatMessageIntervalCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 4),
    _CiscoCableIronBusStatMessageIntervalCurrent_Type()
)
ciscoCableIronBusStatMessageIntervalCurrent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMessageIntervalCurrent.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMessageIntervalCurrent.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMessageIntervalCurrent.setDescription("This object specifies Iron Bus warning message interval currently in CMTS being monitored. which from 0 to 60 minutes. Setting the object to 2 will remove the configuration. Setting the object to 0 will not log any warning message.")


class _CiscoCableIronBusStatBandwidthCurrent_Type(NonZeroPercent):
    """Custom type ciscoCableIronBusStatBandwidthCurrent based on NonZeroPercent"""
    defaultValue = 90

    subtypeSpec = NonZeroPercent.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 100),
    )


_CiscoCableIronBusStatBandwidthCurrent_Type.__name__ = "NonZeroPercent"
_CiscoCableIronBusStatBandwidthCurrent_Object = MibTableColumn
ciscoCableIronBusStatBandwidthCurrent = _CiscoCableIronBusStatBandwidthCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 5),
    _CiscoCableIronBusStatBandwidthCurrent_Type()
)
ciscoCableIronBusStatBandwidthCurrent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatBandwidthCurrent.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatBandwidthCurrent.setDescription("This object specifies Iron Bus bandwidth usage thresholds currently in CMTS being monitored. The following values range from 50 to 100. Setting the object to 90 is remove the configuration and set it to default configuration.")


class _CiscoCableIronBusStatMessageIntervalDefault_Type(Integer32):
    """Custom type ciscoCableIronBusStatMessageIntervalDefault based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CiscoCableIronBusStatMessageIntervalDefault_Type.__name__ = "Integer32"
_CiscoCableIronBusStatMessageIntervalDefault_Object = MibTableColumn
ciscoCableIronBusStatMessageIntervalDefault = _CiscoCableIronBusStatMessageIntervalDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 6),
    _CiscoCableIronBusStatMessageIntervalDefault_Type()
)
ciscoCableIronBusStatMessageIntervalDefault.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMessageIntervalDefault.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMessageIntervalDefault.setUnits("minutes")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMessageIntervalDefault.setDescription("This object specifies Iron Bus warning message interval by default. The default value of this object is 2.")


class _CiscoCableIronBusStatBandwidthDefault_Type(NonZeroPercent):
    """Custom type ciscoCableIronBusStatBandwidthDefault based on NonZeroPercent"""
    defaultValue = 90

    subtypeSpec = NonZeroPercent.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoCableIronBusStatBandwidthDefault_Type.__name__ = "NonZeroPercent"
_CiscoCableIronBusStatBandwidthDefault_Object = MibTableColumn
ciscoCableIronBusStatBandwidthDefault = _CiscoCableIronBusStatBandwidthDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 7),
    _CiscoCableIronBusStatBandwidthDefault_Type()
)
ciscoCableIronBusStatBandwidthDefault.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatBandwidthDefault.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatBandwidthDefault.setDescription("This object specifies the default Iron Bus bandwidth usage thresholds in CMTS being monitored. The default value is 90.")
_CiscoCableIronBusStatFibPktsRcv_Type = Counter64
_CiscoCableIronBusStatFibPktsRcv_Object = MibTableColumn
ciscoCableIronBusStatFibPktsRcv = _CiscoCableIronBusStatFibPktsRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 8),
    _CiscoCableIronBusStatFibPktsRcv_Type()
)
ciscoCableIronBusStatFibPktsRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibPktsRcv.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibPktsRcv.setDescription("This object specifies the Fib received packets per second.")
_CiscoCableIronBusStatFibBytesRcv_Type = Counter64
_CiscoCableIronBusStatFibBytesRcv_Object = MibTableColumn
ciscoCableIronBusStatFibBytesRcv = _CiscoCableIronBusStatFibBytesRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 9),
    _CiscoCableIronBusStatFibBytesRcv_Type()
)
ciscoCableIronBusStatFibBytesRcv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibBytesRcv.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibBytesRcv.setDescription("This object specifies the Fib received bytes per second.")
_CiscoCableIronBusStatTibPktsSent_Type = Counter64
_CiscoCableIronBusStatTibPktsSent_Object = MibTableColumn
ciscoCableIronBusStatTibPktsSent = _CiscoCableIronBusStatTibPktsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 10),
    _CiscoCableIronBusStatTibPktsSent_Type()
)
ciscoCableIronBusStatTibPktsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibPktsSent.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibPktsSent.setDescription("This object specifies the Fib sent packets per second.")
_CiscoCableIronBusStatTibByteSent_Type = Counter64
_CiscoCableIronBusStatTibByteSent_Object = MibTableColumn
ciscoCableIronBusStatTibByteSent = _CiscoCableIronBusStatTibByteSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 11),
    _CiscoCableIronBusStatTibByteSent_Type()
)
ciscoCableIronBusStatTibByteSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibByteSent.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibByteSent.setDescription("This object specifies the Fib sent Bytes per second.")
_CiscoCableIronBusStatFibPktsPerSec_Type = Counter64
_CiscoCableIronBusStatFibPktsPerSec_Object = MibTableColumn
ciscoCableIronBusStatFibPktsPerSec = _CiscoCableIronBusStatFibPktsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 12),
    _CiscoCableIronBusStatFibPktsPerSec_Type()
)
ciscoCableIronBusStatFibPktsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibPktsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatFibPktsPerSec.setDescription("This object specifies the Fib throughput Bytes per second.")
_CiscoCableIronBusStatTibPktPerSec_Type = Counter64
_CiscoCableIronBusStatTibPktPerSec_Object = MibTableColumn
ciscoCableIronBusStatTibPktPerSec = _CiscoCableIronBusStatTibPktPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 1, 1, 1, 13),
    _CiscoCableIronBusStatTibPktPerSec_Type()
)
ciscoCableIronBusStatTibPktPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibPktPerSec.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatTibPktPerSec.setDescription("This object specifies the Tib throughput Bytes per second.")
_CiscoCableIronBusStatMIBConform_ObjectIdentity = ObjectIdentity
ciscoCableIronBusStatMIBConform = _CiscoCableIronBusStatMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 2)
)
_CiscoCableIronBusStatMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCableIronBusStatMIBCompliances = _CiscoCableIronBusStatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 2, 1)
)
_CiscoCableIronBusStatMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCableIronBusStatMIBGroups = _CiscoCableIronBusStatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 2, 2)
)

# Managed Objects groups

ciscoCableIronBusStatObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 2, 2, 1)
)
ciscoCableIronBusStatObjectGroup.setObjects(
      *(("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatFibBandwidth"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatMessageIntervalCurrent"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatBandwidthCurrent"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatBandwidthDefault"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatFibPktsRcv"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatFibBytesRcv"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatTibPktsSent"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatTibByteSent"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatFibPktsPerSec"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatTibPktPerSec"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatTibBandwidth"),
        ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatMessageIntervalDefault"))
)
if mibBuilder.loadTexts:
    ciscoCableIronBusStatObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableIronBusStatObjectGroup.setDescription("A collection of objects providing CMTS Iron Bus Statistics being monitored.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCableIronBusStatMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 821, 2, 1, 1)
)
ciscoCableIronBusStatMIBCompliance.setObjects(
    ("CISCO-CABLE-IRON-BUS-STAT-MIB", "ciscoCableIronBusStatObjectGroup")
)
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableIronBusStatMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Cable Iron Bus Statistics MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-IRON-BUS-STAT-MIB",
    **{"ciscoCableIronBusStatMIB": ciscoCableIronBusStatMIB,
       "ciscoCableIronBusStatMIBNotifs": ciscoCableIronBusStatMIBNotifs,
       "ciscoCableIronBusStatMIBObjects": ciscoCableIronBusStatMIBObjects,
       "ciscoCableIronBusStatTable": ciscoCableIronBusStatTable,
       "ciscoCableIronBusStatEntry": ciscoCableIronBusStatEntry,
       "ciscoCableIronBusStatIndex": ciscoCableIronBusStatIndex,
       "ciscoCableIronBusStatFibBandwidth": ciscoCableIronBusStatFibBandwidth,
       "ciscoCableIronBusStatTibBandwidth": ciscoCableIronBusStatTibBandwidth,
       "ciscoCableIronBusStatMessageIntervalCurrent": ciscoCableIronBusStatMessageIntervalCurrent,
       "ciscoCableIronBusStatBandwidthCurrent": ciscoCableIronBusStatBandwidthCurrent,
       "ciscoCableIronBusStatMessageIntervalDefault": ciscoCableIronBusStatMessageIntervalDefault,
       "ciscoCableIronBusStatBandwidthDefault": ciscoCableIronBusStatBandwidthDefault,
       "ciscoCableIronBusStatFibPktsRcv": ciscoCableIronBusStatFibPktsRcv,
       "ciscoCableIronBusStatFibBytesRcv": ciscoCableIronBusStatFibBytesRcv,
       "ciscoCableIronBusStatTibPktsSent": ciscoCableIronBusStatTibPktsSent,
       "ciscoCableIronBusStatTibByteSent": ciscoCableIronBusStatTibByteSent,
       "ciscoCableIronBusStatFibPktsPerSec": ciscoCableIronBusStatFibPktsPerSec,
       "ciscoCableIronBusStatTibPktPerSec": ciscoCableIronBusStatTibPktPerSec,
       "ciscoCableIronBusStatMIBConform": ciscoCableIronBusStatMIBConform,
       "ciscoCableIronBusStatMIBCompliances": ciscoCableIronBusStatMIBCompliances,
       "ciscoCableIronBusStatMIBCompliance": ciscoCableIronBusStatMIBCompliance,
       "ciscoCableIronBusStatMIBGroups": ciscoCableIronBusStatMIBGroups,
       "ciscoCableIronBusStatObjectGroup": ciscoCableIronBusStatObjectGroup}
)

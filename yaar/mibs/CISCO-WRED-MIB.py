# SNMP MIB module (CISCO-WRED-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WRED-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:46 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWredMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83)
)
if mibBuilder.loadTexts:
    ciscoWredMIB.setRevisions(
        ("1997-07-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWredMIB.setLastUpdated("9707180000Z")
if mibBuilder.loadTexts:
    ciscoWredMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWredMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: tgrennan-group@cisco.com")
if mibBuilder.loadTexts:
    ciscoWredMIB.setDescription("Cisco WRED MIB - Overview Cisco Weighted Random Early Detection/Drop is a method which avoids traffic congestion on an output interface. Congestion is detected by computing the average output queue size against preset thresholds. WRED support are on the IP fast switching and IP flow switching only. It does not apply to IP process switching. This MIB incorporates objects from the Cisco WRED line interfaces. Its purpose is to provide Weighted Random Early Detection/Drop packet configuration and packet filtering information. WRED are configured/enabled through the CLI command. Defaults configuration values are assigned and values can be modified through additional CLI commands. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWredMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWredMIBObjects = _CiscoWredMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1)
)
_CwredConfig_ObjectIdentity = ObjectIdentity
cwredConfig = _CwredConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1)
)
_CwredConfigGlobTable_Object = MibTable
cwredConfigGlobTable = _CwredConfigGlobTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwredConfigGlobTable.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigGlobTable.setDescription("A table of WRED global configuration variables.")
_CwredConfigGlobEntry_Object = MibTableRow
cwredConfigGlobEntry = _CwredConfigGlobEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 1, 1)
)
cwredConfigGlobEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwredConfigGlobEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigGlobEntry.setDescription("A collection of configuration entries on this interface. Entries are created and deleted via red command line interface.")
_CwredConfigGlobQueueWeight_Type = Integer32
_CwredConfigGlobQueueWeight_Object = MibTableColumn
cwredConfigGlobQueueWeight = _CwredConfigGlobQueueWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 1, 1, 1),
    _CwredConfigGlobQueueWeight_Type()
)
cwredConfigGlobQueueWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredConfigGlobQueueWeight.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigGlobQueueWeight.setDescription("The decay factor for the queue average calculation. Numbers are 2's exponent up to 16. The smaller the number, the faster it decays.")
_CwredConfigPrecedTable_Object = MibTable
cwredConfigPrecedTable = _CwredConfigPrecedTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cwredConfigPrecedTable.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigPrecedTable.setDescription("A table of WRED configuration values with respect to the IP precedence of packets.")
_CwredConfigPrecedEntry_Object = MibTableRow
cwredConfigPrecedEntry = _CwredConfigPrecedEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 2, 1)
)
cwredConfigPrecedEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WRED-MIB", "cwredConfigPrecedPrecedence"),
)
if mibBuilder.loadTexts:
    cwredConfigPrecedEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigPrecedEntry.setDescription("WRED IP precedence configuration table entry. Entries are created and deleted via red command interface.")


class _CwredConfigPrecedPrecedence_Type(Integer32):
    """Custom type cwredConfigPrecedPrecedence based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CwredConfigPrecedPrecedence_Type.__name__ = "Integer32"
_CwredConfigPrecedPrecedence_Object = MibTableColumn
cwredConfigPrecedPrecedence = _CwredConfigPrecedPrecedence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 2, 1, 1),
    _CwredConfigPrecedPrecedence_Type()
)
cwredConfigPrecedPrecedence.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwredConfigPrecedPrecedence.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigPrecedPrecedence.setDescription("The IP precedence of this entry.")
_CwredConfigPrecedMinDepthThreshold_Type = Integer32
_CwredConfigPrecedMinDepthThreshold_Object = MibTableColumn
cwredConfigPrecedMinDepthThreshold = _CwredConfigPrecedMinDepthThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 2, 1, 2),
    _CwredConfigPrecedMinDepthThreshold_Type()
)
cwredConfigPrecedMinDepthThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredConfigPrecedMinDepthThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigPrecedMinDepthThreshold.setUnits("packets")
if mibBuilder.loadTexts:
    cwredConfigPrecedMinDepthThreshold.setDescription("The average queue depth at which WRED begins to drop packets.")
_CwredConfigPrecedMaxDepthThreshold_Type = Integer32
_CwredConfigPrecedMaxDepthThreshold_Object = MibTableColumn
cwredConfigPrecedMaxDepthThreshold = _CwredConfigPrecedMaxDepthThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 2, 1, 3),
    _CwredConfigPrecedMaxDepthThreshold_Type()
)
cwredConfigPrecedMaxDepthThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredConfigPrecedMaxDepthThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigPrecedMaxDepthThreshold.setUnits("packets")
if mibBuilder.loadTexts:
    cwredConfigPrecedMaxDepthThreshold.setDescription("The average queue depth at which WRED may begin to drop all packets.")
_CwredConfigPrecedPktsDropFraction_Type = Integer32
_CwredConfigPrecedPktsDropFraction_Object = MibTableColumn
cwredConfigPrecedPktsDropFraction = _CwredConfigPrecedPktsDropFraction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 1, 2, 1, 4),
    _CwredConfigPrecedPktsDropFraction_Type()
)
cwredConfigPrecedPktsDropFraction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredConfigPrecedPktsDropFraction.setStatus("current")
if mibBuilder.loadTexts:
    cwredConfigPrecedPktsDropFraction.setDescription("The fraction of packets to be dropped when the average queue depth is above cwredConfigPrecedMinDepthThreshold but below cwredConfigPrecedMaxDepthThreshold.")
_CwredStats_ObjectIdentity = ObjectIdentity
cwredStats = _CwredStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2)
)
_CwredQueueTable_Object = MibTable
cwredQueueTable = _CwredQueueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwredQueueTable.setStatus("current")
if mibBuilder.loadTexts:
    cwredQueueTable.setDescription("A table of WRED queue status variable.")
_CwredQueueEntry_Object = MibTableRow
cwredQueueEntry = _CwredQueueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cwredQueueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwredQueueEntry.setDescription("A table of WRED queue status variable entry. Entries are created and deleted via the red command line interface.")
_CwredQueueAverage_Type = Gauge32
_CwredQueueAverage_Object = MibTableColumn
cwredQueueAverage = _CwredQueueAverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 1, 1, 1),
    _CwredQueueAverage_Type()
)
cwredQueueAverage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredQueueAverage.setStatus("current")
if mibBuilder.loadTexts:
    cwredQueueAverage.setUnits("packets")
if mibBuilder.loadTexts:
    cwredQueueAverage.setDescription("The computed queue average length.")
_CwredQueueDepth_Type = Gauge32
_CwredQueueDepth_Object = MibTableColumn
cwredQueueDepth = _CwredQueueDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 1, 1, 2),
    _CwredQueueDepth_Type()
)
cwredQueueDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredQueueDepth.setStatus("current")
if mibBuilder.loadTexts:
    cwredQueueDepth.setUnits("packets")
if mibBuilder.loadTexts:
    cwredQueueDepth.setDescription("The number of buffers/particles currently withheld in queue.")
_CwredStatTable_Object = MibTable
cwredStatTable = _CwredStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cwredStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cwredStatTable.setDescription("A table of WRED status information with respect to the IP precedence of packets.")
_CwredStatEntry_Object = MibTableRow
cwredStatEntry = _CwredStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cwredStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwredStatEntry.setDescription("The WRED interface status information entry. Entries are created and deleted via the red red command line interface.")
_CwredStatSwitchedPkts_Type = Counter32
_CwredStatSwitchedPkts_Object = MibTableColumn
cwredStatSwitchedPkts = _CwredStatSwitchedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 2, 1, 1),
    _CwredStatSwitchedPkts_Type()
)
cwredStatSwitchedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredStatSwitchedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cwredStatSwitchedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cwredStatSwitchedPkts.setDescription("The number of packets output by WRED.")
_CwredStatRandomFilteredPkts_Type = Counter32
_CwredStatRandomFilteredPkts_Object = MibTableColumn
cwredStatRandomFilteredPkts = _CwredStatRandomFilteredPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 2, 1, 2),
    _CwredStatRandomFilteredPkts_Type()
)
cwredStatRandomFilteredPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredStatRandomFilteredPkts.setStatus("current")
if mibBuilder.loadTexts:
    cwredStatRandomFilteredPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cwredStatRandomFilteredPkts.setDescription("The number of packets filtered/dropped due to average queue length exceeds cwredConfigMinDepthThreshold and meet a defined random drop policy.")
_CwredStatMaxFilteredPkts_Type = Counter32
_CwredStatMaxFilteredPkts_Object = MibTableColumn
cwredStatMaxFilteredPkts = _CwredStatMaxFilteredPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 1, 2, 2, 1, 3),
    _CwredStatMaxFilteredPkts_Type()
)
cwredStatMaxFilteredPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwredStatMaxFilteredPkts.setStatus("current")
if mibBuilder.loadTexts:
    cwredStatMaxFilteredPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cwredStatMaxFilteredPkts.setDescription("The number of packets filtered/dropped due to average queue length exceeds cwredConfigMaxDepthThreshold.")
_CiscoWredMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWredMIBConformance = _CiscoWredMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 3)
)
_CiscoWredMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWredMIBCompliances = _CiscoWredMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 3, 1)
)
_CiscoWredMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWredMIBGroups = _CiscoWredMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 3, 2)
)
cwredConfigGlobEntry.registerAugmentions(
    ("CISCO-WRED-MIB",
     "cwredQueueEntry")
)
cwredQueueEntry.setIndexNames(*cwredConfigGlobEntry.getIndexNames())
cwredConfigPrecedEntry.registerAugmentions(
    ("CISCO-WRED-MIB",
     "cwredStatEntry")
)
cwredStatEntry.setIndexNames(*cwredConfigPrecedEntry.getIndexNames())

# Managed Objects groups

ciscoWredMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 3, 2, 1)
)
ciscoWredMIBGroup.setObjects(
      *(("CISCO-WRED-MIB", "cwredConfigGlobQueueWeight"),
        ("CISCO-WRED-MIB", "cwredConfigPrecedMinDepthThreshold"),
        ("CISCO-WRED-MIB", "cwredConfigPrecedMaxDepthThreshold"),
        ("CISCO-WRED-MIB", "cwredConfigPrecedPktsDropFraction"),
        ("CISCO-WRED-MIB", "cwredQueueAverage"),
        ("CISCO-WRED-MIB", "cwredQueueDepth"),
        ("CISCO-WRED-MIB", "cwredStatSwitchedPkts"),
        ("CISCO-WRED-MIB", "cwredStatRandomFilteredPkts"),
        ("CISCO-WRED-MIB", "cwredStatMaxFilteredPkts"))
)
if mibBuilder.loadTexts:
    ciscoWredMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWredMIBGroup.setDescription("A collection of objects providing WRED monitoring.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWredMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 83, 3, 1, 1)
)
ciscoWredMIBCompliance.setObjects(
    ("CISCO-WRED-MIB", "ciscoWredMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoWredMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWredMIBCompliance.setDescription("The compliance statement for entities which implement the WRED on a Cisco RSP platform.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WRED-MIB",
    **{"ciscoWredMIB": ciscoWredMIB,
       "ciscoWredMIBObjects": ciscoWredMIBObjects,
       "cwredConfig": cwredConfig,
       "cwredConfigGlobTable": cwredConfigGlobTable,
       "cwredConfigGlobEntry": cwredConfigGlobEntry,
       "cwredConfigGlobQueueWeight": cwredConfigGlobQueueWeight,
       "cwredConfigPrecedTable": cwredConfigPrecedTable,
       "cwredConfigPrecedEntry": cwredConfigPrecedEntry,
       "cwredConfigPrecedPrecedence": cwredConfigPrecedPrecedence,
       "cwredConfigPrecedMinDepthThreshold": cwredConfigPrecedMinDepthThreshold,
       "cwredConfigPrecedMaxDepthThreshold": cwredConfigPrecedMaxDepthThreshold,
       "cwredConfigPrecedPktsDropFraction": cwredConfigPrecedPktsDropFraction,
       "cwredStats": cwredStats,
       "cwredQueueTable": cwredQueueTable,
       "cwredQueueEntry": cwredQueueEntry,
       "cwredQueueAverage": cwredQueueAverage,
       "cwredQueueDepth": cwredQueueDepth,
       "cwredStatTable": cwredStatTable,
       "cwredStatEntry": cwredStatEntry,
       "cwredStatSwitchedPkts": cwredStatSwitchedPkts,
       "cwredStatRandomFilteredPkts": cwredStatRandomFilteredPkts,
       "cwredStatMaxFilteredPkts": cwredStatMaxFilteredPkts,
       "ciscoWredMIBConformance": ciscoWredMIBConformance,
       "ciscoWredMIBCompliances": ciscoWredMIBCompliances,
       "ciscoWredMIBCompliance": ciscoWredMIBCompliance,
       "ciscoWredMIBGroups": ciscoWredMIBGroups,
       "ciscoWredMIBGroup": ciscoWredMIBGroup}
)

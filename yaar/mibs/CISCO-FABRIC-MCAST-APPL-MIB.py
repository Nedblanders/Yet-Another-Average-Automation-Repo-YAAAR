# SNMP MIB module (CISCO-FABRIC-MCAST-APPL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FABRIC-MCAST-APPL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:26 2026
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

(CfmPoolIndex,) = mibBuilder.importSymbols(
    "CISCO-FABRIC-MCAST-MIB",
    "CfmPoolIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entLogicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entLogicalIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoFabricMcastApplMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256)
)
if mibBuilder.loadTexts:
    ciscoFabricMcastApplMIB.setRevisions(
        ("2002-12-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFabricMcastApplMIB.setLastUpdated("200212180000Z")
if mibBuilder.loadTexts:
    ciscoFabricMcastApplMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFabricMcastApplMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-fabric@cisco.com")
if mibBuilder.loadTexts:
    ciscoFabricMcastApplMIB.setDescription("Fabric multicast resource MIB module. This MIB module is used for managing/tracking the fabric multicast resource application related information. Acronyms and terms: FGID - Fabric Multicast Group Identifier.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoFabricMcastApplMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFabricMcastApplMIBObjects = _CiscoFabricMcastApplMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1)
)
_CfmaAppl_ObjectIdentity = ObjectIdentity
cfmaAppl = _CfmaAppl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1)
)
_CfmaApplTable_Object = MibTable
cfmaApplTable = _CfmaApplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cfmaApplTable.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplTable.setDescription("This table contains fabric multicast resource usage for a particular fabric multicast client application.")
_CfmaApplEntry_Object = MibTableRow
cfmaApplEntry = _CfmaApplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1, 1)
)
cfmaApplEntry.setIndexNames(
    (0, "ENTITY-MIB", "entLogicalIndex"),
    (0, "CISCO-FABRIC-MCAST-APPL-MIB", "cfmaApplId"),
)
if mibBuilder.loadTexts:
    cfmaApplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplEntry.setDescription("The information regarding a single application that uses fabric multicast resource in a logical router. An entry of this table is created when a fabric multicast client application is registered to fabric software for the use of fabric multicast resource from a logical router. A logical router is identified by the value of mib-2 in entLogicalType object of ENTITY-MIB. An entry of this table is deleted when a fabric multicast client application unregistered the use of fabric multicast resource.")
_CfmaApplId_Type = Unsigned32
_CfmaApplId_Object = MibTableColumn
cfmaApplId = _CfmaApplId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1, 1, 1),
    _CfmaApplId_Type()
)
cfmaApplId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfmaApplId.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplId.setDescription("An unique value, greater than zero, for each fabric client application that uses fabric multicast resource.")


class _CfmaApplName_Type(SnmpAdminString):
    """Custom type cfmaApplName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )


_CfmaApplName_Type.__name__ = "SnmpAdminString"
_CfmaApplName_Object = MibTableColumn
cfmaApplName = _CfmaApplName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1, 1, 2),
    _CfmaApplName_Type()
)
cfmaApplName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmaApplName.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplName.setDescription("The name of this fabric multicast client application.")
_CfmaApplInuseFgids_Type = Gauge32
_CfmaApplInuseFgids_Object = MibTableColumn
cfmaApplInuseFgids = _CfmaApplInuseFgids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1, 1, 3),
    _CfmaApplInuseFgids_Type()
)
cfmaApplInuseFgids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmaApplInuseFgids.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplInuseFgids.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmaApplInuseFgids.setDescription("The number of FGIDs that are currently in use by this application.")
_CfmaApplHighWaterInuseFGIDs_Type = Gauge32
_CfmaApplHighWaterInuseFGIDs_Object = MibTableColumn
cfmaApplHighWaterInuseFGIDs = _CfmaApplHighWaterInuseFGIDs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1, 1, 4),
    _CfmaApplHighWaterInuseFGIDs_Type()
)
cfmaApplHighWaterInuseFGIDs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmaApplHighWaterInuseFGIDs.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplHighWaterInuseFGIDs.setUnits("fgid")
if mibBuilder.loadTexts:
    cfmaApplHighWaterInuseFGIDs.setDescription("The highest number of FGIDs that was in use by this application.")
_CfmaApplPoolId_Type = CfmPoolIndex
_CfmaApplPoolId_Object = MibTableColumn
cfmaApplPoolId = _CfmaApplPoolId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 1, 1, 1, 1, 5),
    _CfmaApplPoolId_Type()
)
cfmaApplPoolId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfmaApplPoolId.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplPoolId.setDescription("The fabric multicast resource pool id for the resource pool which is used by this application.")
_CfmaMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cfmaMIBNotificationPrefix = _CfmaMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 2)
)
_CfmaMIBNotifications_ObjectIdentity = ObjectIdentity
cfmaMIBNotifications = _CfmaMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 2, 0)
)
_CfmaMIBConformance_ObjectIdentity = ObjectIdentity
cfmaMIBConformance = _CfmaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 3)
)
_CfmaMIBCompliances_ObjectIdentity = ObjectIdentity
cfmaMIBCompliances = _CfmaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 3, 1)
)
_CfmaMIBGroups_ObjectIdentity = ObjectIdentity
cfmaMIBGroups = _CfmaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 3, 2)
)

# Managed Objects groups

cfmaApplGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 3, 2, 1)
)
cfmaApplGroup.setObjects(
      *(("CISCO-FABRIC-MCAST-APPL-MIB", "cfmaApplName"),
        ("CISCO-FABRIC-MCAST-APPL-MIB", "cfmaApplInuseFgids"),
        ("CISCO-FABRIC-MCAST-APPL-MIB", "cfmaApplHighWaterInuseFGIDs"),
        ("CISCO-FABRIC-MCAST-APPL-MIB", "cfmaApplPoolId"))
)
if mibBuilder.loadTexts:
    cfmaApplGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfmaApplGroup.setDescription("A collection of objects providing information for the applications that use the fabric multicast resource.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cfmaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 256, 3, 1, 1)
)
cfmaMIBCompliance.setObjects(
    ("CISCO-FABRIC-MCAST-APPL-MIB", "cfmaApplGroup")
)
if mibBuilder.loadTexts:
    cfmaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfmaMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-FABRIC-MCAST-APPL-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FABRIC-MCAST-APPL-MIB",
    **{"ciscoFabricMcastApplMIB": ciscoFabricMcastApplMIB,
       "ciscoFabricMcastApplMIBObjects": ciscoFabricMcastApplMIBObjects,
       "cfmaAppl": cfmaAppl,
       "cfmaApplTable": cfmaApplTable,
       "cfmaApplEntry": cfmaApplEntry,
       "cfmaApplId": cfmaApplId,
       "cfmaApplName": cfmaApplName,
       "cfmaApplInuseFgids": cfmaApplInuseFgids,
       "cfmaApplHighWaterInuseFGIDs": cfmaApplHighWaterInuseFGIDs,
       "cfmaApplPoolId": cfmaApplPoolId,
       "cfmaMIBNotificationPrefix": cfmaMIBNotificationPrefix,
       "cfmaMIBNotifications": cfmaMIBNotifications,
       "cfmaMIBConformance": cfmaMIBConformance,
       "cfmaMIBCompliances": cfmaMIBCompliances,
       "cfmaMIBCompliance": cfmaMIBCompliance,
       "cfmaMIBGroups": cfmaMIBGroups,
       "cfmaApplGroup": cfmaApplGroup}
)

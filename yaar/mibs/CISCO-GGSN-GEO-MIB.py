# SNMP MIB module (CISCO-GGSN-GEO-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GGSN-GEO-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:35 2026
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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

cggsnGeoMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 724)
)
if mibBuilder.loadTexts:
    cggsnGeoMIB.setRevisions(
        ("2010-02-19 00:00",)
    )
if mibBuilder.loadTexts:
    cggsnGeoMIB.setLastUpdated("201002190000Z")
if mibBuilder.loadTexts:
    cggsnGeoMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cggsnGeoMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    cggsnGeoMIB.setDescription("This MIB provide additional information for passive interface configured for each OSPF process, independent of object creation in the corresponding OSPF MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CggsnGeoPassiveTable_Object = MibTable
cggsnGeoPassiveTable = _CggsnGeoPassiveTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1)
)
if mibBuilder.loadTexts:
    cggsnGeoPassiveTable.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoPassiveTable.setDescription("This table contains information about passive interfaces configured in each OSPF process. Further this table provides information about passive interfaces either enabled(active) or in standby mode.")
_CggsnGeoPassiveEntry_Object = MibTableRow
cggsnGeoPassiveEntry = _CggsnGeoPassiveEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1, 1)
)
cggsnGeoPassiveEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-GGSN-GEO-MIB", "cggsnGeoProcessNumber"),
)
if mibBuilder.loadTexts:
    cggsnGeoPassiveEntry.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoPassiveEntry.setDescription("An entry is created or removed whenever a interface related configuation operation is performed under the OSPF process. For Example : Ethernet1/0 interface has ifIndex value as 5. The ifIndex of 5 is a passive interface of particular OSPF process which copies the name of the particular interface to this object . Based on this example Ethernet1/0 is going copy to the object. Otherwise ifIndex is not a passive interface this object content will be NULL.")


class _CggsnGeoProcessNumber_Type(Unsigned32):
    """Custom type cggsnGeoProcessNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CggsnGeoProcessNumber_Type.__name__ = "Unsigned32"
_CggsnGeoProcessNumber_Object = MibTableColumn
cggsnGeoProcessNumber = _CggsnGeoProcessNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1, 1, 1),
    _CggsnGeoProcessNumber_Type()
)
cggsnGeoProcessNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cggsnGeoProcessNumber.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoProcessNumber.setDescription("Specifies the process identifier for each OSPF configured interface")


class _CggsnGeoPassiveStdbyIfName_Type(SnmpAdminString):
    """Custom type cggsnGeoPassiveStdbyIfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CggsnGeoPassiveStdbyIfName_Type.__name__ = "SnmpAdminString"
_CggsnGeoPassiveStdbyIfName_Object = MibTableColumn
cggsnGeoPassiveStdbyIfName = _CggsnGeoPassiveStdbyIfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1, 1, 2),
    _CggsnGeoPassiveStdbyIfName_Type()
)
cggsnGeoPassiveStdbyIfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnGeoPassiveStdbyIfName.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoPassiveStdbyIfName.setDescription("This variable specfies name of the passive interface configured")
_CggsnGeoPassiveIfOnStdby_Type = TruthValue
_CggsnGeoPassiveIfOnStdby_Object = MibTableColumn
cggsnGeoPassiveIfOnStdby = _CggsnGeoPassiveIfOnStdby_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1, 1, 3),
    _CggsnGeoPassiveIfOnStdby_Type()
)
cggsnGeoPassiveIfOnStdby.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnGeoPassiveIfOnStdby.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoPassiveIfOnStdby.setDescription("This object indicates whether the passive interface is configured in standby mode or not. The value of this object 'true' indicates, the standby mode is configured, otherwise the standby mode is not configured.")
_CggsnGeoVRFEnabled_Type = TruthValue
_CggsnGeoVRFEnabled_Object = MibTableColumn
cggsnGeoVRFEnabled = _CggsnGeoVRFEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1, 1, 4),
    _CggsnGeoVRFEnabled_Type()
)
cggsnGeoVRFEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cggsnGeoVRFEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoVRFEnabled.setDescription("This object indicates whether the Current OSPF process is bonded with VRF name of the router or not. The value of this object 'true' indicates OSPF process is bonded with VRF name of the router, otherwise the OSPF process is not bonded with VRF name of router.")
_CggsnGeoRowStatus_Type = RowStatus
_CggsnGeoRowStatus_Object = MibTableColumn
cggsnGeoRowStatus = _CggsnGeoRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 1, 1, 5),
    _CggsnGeoRowStatus_Type()
)
cggsnGeoRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cggsnGeoRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoRowStatus.setDescription("This object is used to manage creation and deletion of rows in this table. Objects in this row cannot be modified when this entry is 'active'.")
_CggsnGeoConformance_ObjectIdentity = ObjectIdentity
cggsnGeoConformance = _CggsnGeoConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 2)
)
_CggsnGeogroups_ObjectIdentity = ObjectIdentity
cggsnGeogroups = _CggsnGeogroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 2, 1)
)
_CggsnGeoCompliances_ObjectIdentity = ObjectIdentity
cggsnGeoCompliances = _CggsnGeoCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 2, 2)
)

# Managed Objects groups

cggsnGeoPassiveGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 2, 1, 1)
)
cggsnGeoPassiveGroup.setObjects(
      *(("CISCO-GGSN-GEO-MIB", "cggsnGeoPassiveStdbyIfName"),
        ("CISCO-GGSN-GEO-MIB", "cggsnGeoPassiveIfOnStdby"),
        ("CISCO-GGSN-GEO-MIB", "cggsnGeoVRFEnabled"),
        ("CISCO-GGSN-GEO-MIB", "cggsnGeoRowStatus"))
)
if mibBuilder.loadTexts:
    cggsnGeoPassiveGroup.setStatus("current")
if mibBuilder.loadTexts:
    cggsnGeoPassiveGroup.setDescription("These objects are used to provide information about passive standby interface configuration in OSPF interface")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cggsnGeoCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 724, 2, 2, 1)
)
cggsnGeoCompliance.setObjects(
    ("CISCO-GGSN-GEO-MIB", "cggsnGeoPassiveGroup")
)
if mibBuilder.loadTexts:
    cggsnGeoCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cggsnGeoCompliance.setDescription("The Compilance Stament for the agent they support CISCO-GGSN-GEO-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GGSN-GEO-MIB",
    **{"cggsnGeoMIB": cggsnGeoMIB,
       "cggsnGeoPassiveTable": cggsnGeoPassiveTable,
       "cggsnGeoPassiveEntry": cggsnGeoPassiveEntry,
       "cggsnGeoProcessNumber": cggsnGeoProcessNumber,
       "cggsnGeoPassiveStdbyIfName": cggsnGeoPassiveStdbyIfName,
       "cggsnGeoPassiveIfOnStdby": cggsnGeoPassiveIfOnStdby,
       "cggsnGeoVRFEnabled": cggsnGeoVRFEnabled,
       "cggsnGeoRowStatus": cggsnGeoRowStatus,
       "cggsnGeoConformance": cggsnGeoConformance,
       "cggsnGeogroups": cggsnGeogroups,
       "cggsnGeoPassiveGroup": cggsnGeoPassiveGroup,
       "cggsnGeoCompliances": cggsnGeoCompliances,
       "cggsnGeoCompliance": cggsnGeoCompliance}
)

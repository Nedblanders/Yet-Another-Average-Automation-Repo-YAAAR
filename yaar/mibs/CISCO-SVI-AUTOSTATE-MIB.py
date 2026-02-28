# SNMP MIB module (CISCO-SVI-AUTOSTATE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SVI-AUTOSTATE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:06:31 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSVIAutostateMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376)
)
if mibBuilder.loadTexts:
    ciscoSVIAutostateMIB.setRevisions(
        ("2004-04-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSVIAutostateMIB.setLastUpdated("200404060000Z")
if mibBuilder.loadTexts:
    ciscoSVIAutostateMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSVIAutostateMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSVIAutostateMIB.setDescription("The MIB module is for configuration of the switch virtual interface (SVI) autostate feature. Autostate feature is a mechanism to calculate the state of a SVI dynamically when some condition occurs such as a failure of a participating interface in that SVI.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSVIAutostateMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSVIAutostateMIBNotifs = _CiscoSVIAutostateMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 0)
)
_CiscoSVIAutostateMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSVIAutostateMIBObjects = _CiscoSVIAutostateMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1)
)
_CsaGlobal_ObjectIdentity = ObjectIdentity
csaGlobal = _CsaGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 1)
)
_CsaFeatureEnable_Type = TruthValue
_CsaFeatureEnable_Object = MibScalar
csaFeatureEnable = _CsaFeatureEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 1, 1),
    _CsaFeatureEnable_Type()
)
csaFeatureEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csaFeatureEnable.setStatus("current")
if mibBuilder.loadTexts:
    csaFeatureEnable.setDescription("This object indicates whether the autostate feature is enabled. If it is set to 'false', the feature is disabled in the device and the value of csaInterfaceMode does not take effect.")


class _CsaTrackedVlansLow_Type(OctetString):
    """Custom type csaTrackedVlansLow based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CsaTrackedVlansLow_Type.__name__ = "OctetString"
_CsaTrackedVlansLow_Object = MibScalar
csaTrackedVlansLow = _CsaTrackedVlansLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 1, 2),
    _CsaTrackedVlansLow_Type()
)
csaTrackedVlansLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csaTrackedVlansLow.setStatus("current")
if mibBuilder.loadTexts:
    csaTrackedVlansLow.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 0 to 2047. The first octet corresponds to VLANs with VlanIndex values of 0 through 7; the second octet to VLANs 8 through 15; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is tracked by the SVI autostate feature then the bit corresponding to that VLAN is set to '1'. A tracked VLAN, whose all interfaces having their cdsInterfaceMode object value of 'track' and not in forwarding state, will go down.")


class _CsaTrackedVlansHigh_Type(OctetString):
    """Custom type csaTrackedVlansHigh based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CsaTrackedVlansHigh_Type.__name__ = "OctetString"
_CsaTrackedVlansHigh_Object = MibScalar
csaTrackedVlansHigh = _CsaTrackedVlansHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 1, 3),
    _CsaTrackedVlansHigh_Type()
)
csaTrackedVlansHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csaTrackedVlansHigh.setStatus("current")
if mibBuilder.loadTexts:
    csaTrackedVlansHigh.setDescription("A string of octets containing one bit per VLAN for VLANs with VlanIndex value of 2048 to 4095. The first octet corresponds to VLANs with VlanIndex values of 2048 through 2055; the second octet to VLANs 2056 through 2063; etc. The most significant bit of each octet corresponds to the lowest value VlanIndex in that octet. For each VLAN, if it is tracked by the SVI autostate feature then the bit corresponding to that VLAN is set to '1'. A tracked VLAN, whose all interfaces having their cdsInterfaceMode object value of 'track' and not in forwarding state, will go down.")
_CsaInterface_ObjectIdentity = ObjectIdentity
csaInterface = _CsaInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 2)
)
_CsaIfConfigTable_Object = MibTable
csaIfConfigTable = _CsaIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csaIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    csaIfConfigTable.setDescription("This table contains information and configuration of interface mode regarding the SVI autostate feature.")
_CsaIfConfigEntry_Object = MibTableRow
csaIfConfigEntry = _CsaIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 2, 1, 1)
)
csaIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    csaIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    csaIfConfigEntry.setDescription("There will be an entry for each interface that supports SVI autostate feature. A row instance contains the configured mode at each interface for Autostate purpose.")


class _CsaInterfaceMode_Type(Integer32):
    """Custom type csaInterfaceMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("normal", 1),
          ("exclude", 2),
          ("track", 3))
    )


_CsaInterfaceMode_Type.__name__ = "Integer32"
_CsaInterfaceMode_Object = MibTableColumn
csaInterfaceMode = _CsaInterfaceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 1, 2, 1, 1, 1),
    _CsaInterfaceMode_Type()
)
csaInterfaceMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csaInterfaceMode.setStatus("current")
if mibBuilder.loadTexts:
    csaInterfaceMode.setDescription("This object indicates the interface mode regarding SVI autostate feature. This object only takes effect if the value of csaFeatureEnable object is 'true'. 'normal' indicates that when SVI autostate feature is enabled, this interface will participate normally in the autostate calculation of the SVI which it associates. 'exclude' indicates that when SVI autostate feature is enabled, this interface will be excluded from the autostate calculation of the SVI which it associates. 'track' indicates that when SVI autostate feature is enabled, this interface will be tracked in the autostate calculation of the tracked SVI which it associates. If all tracked interfaces of this SVI go down, the corresponding SVI goes down.")
_CiscoSVIAutostateMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSVIAutostateMIBConformance = _CiscoSVIAutostateMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 2)
)
_CsaMIBCompliances_ObjectIdentity = ObjectIdentity
csaMIBCompliances = _CsaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 2, 1)
)
_CsaMIBGroups_ObjectIdentity = ObjectIdentity
csaMIBGroups = _CsaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 2, 2)
)

# Managed Objects groups

ciscoSVIAutostateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 2, 2, 1)
)
ciscoSVIAutostateGroup.setObjects(
      *(("CISCO-SVI-AUTOSTATE-MIB", "csaFeatureEnable"),
        ("CISCO-SVI-AUTOSTATE-MIB", "csaInterfaceMode"))
)
if mibBuilder.loadTexts:
    ciscoSVIAutostateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSVIAutostateGroup.setDescription("A collection of objects which are used to configure as well as show information regarding the SVI autostate feature.")

ciscoSVITrackedVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 2, 2, 2)
)
ciscoSVITrackedVlanGroup.setObjects(
      *(("CISCO-SVI-AUTOSTATE-MIB", "csaTrackedVlansLow"),
        ("CISCO-SVI-AUTOSTATE-MIB", "csaTrackedVlansHigh"))
)
if mibBuilder.loadTexts:
    ciscoSVITrackedVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSVITrackedVlanGroup.setDescription("A collection of objects which are used to configure as well as show information regarding VLANs tracked by the SVI autostate feature.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

csaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 376, 2, 1, 1)
)
csaMIBCompliance.setObjects(
      *(("CISCO-SVI-AUTOSTATE-MIB", "ciscoSVIAutostateGroup"),
        ("CISCO-SVI-AUTOSTATE-MIB", "ciscoSVITrackedVlanGroup"))
)
if mibBuilder.loadTexts:
    csaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csaMIBCompliance.setDescription("The compliance statement for the CISCO-SVI-AUTOSTATE-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SVI-AUTOSTATE-MIB",
    **{"ciscoSVIAutostateMIB": ciscoSVIAutostateMIB,
       "ciscoSVIAutostateMIBNotifs": ciscoSVIAutostateMIBNotifs,
       "ciscoSVIAutostateMIBObjects": ciscoSVIAutostateMIBObjects,
       "csaGlobal": csaGlobal,
       "csaFeatureEnable": csaFeatureEnable,
       "csaTrackedVlansLow": csaTrackedVlansLow,
       "csaTrackedVlansHigh": csaTrackedVlansHigh,
       "csaInterface": csaInterface,
       "csaIfConfigTable": csaIfConfigTable,
       "csaIfConfigEntry": csaIfConfigEntry,
       "csaInterfaceMode": csaInterfaceMode,
       "ciscoSVIAutostateMIBConformance": ciscoSVIAutostateMIBConformance,
       "csaMIBCompliances": csaMIBCompliances,
       "csaMIBCompliance": csaMIBCompliance,
       "csaMIBGroups": csaMIBGroups,
       "ciscoSVIAutostateGroup": ciscoSVIAutostateGroup,
       "ciscoSVITrackedVlanGroup": ciscoSVITrackedVlanGroup}
)

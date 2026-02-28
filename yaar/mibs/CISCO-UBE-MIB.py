# SNMP MIB module (CISCO-UBE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-UBE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:37 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoUbeMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 764)
)
if mibBuilder.loadTexts:
    ciscoUbeMIB.setRevisions(
        ("2010-11-29 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoUbeMIB.setLastUpdated("201011290000Z")
if mibBuilder.loadTexts:
    ciscoUbeMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUbeMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cube@cisco.com")
if mibBuilder.loadTexts:
    ciscoUbeMIB.setDescription("This MIB describes objects used for managing Cisco Unified Border Element (CUBE). The Cisco Unified Border Element (CUBE) is a Cisco IOS Session Border Controller (SBC) that interconnects independent voice over IP (VoIP) and video over IP networks for data, voice, and video transport")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoUbeMIBObjects_ObjectIdentity = ObjectIdentity
ciscoUbeMIBObjects = _CiscoUbeMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 0)
)
_CubeEnabled_Type = TruthValue
_CubeEnabled_Object = MibScalar
cubeEnabled = _CubeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 0, 1),
    _CubeEnabled_Type()
)
cubeEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cubeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cubeEnabled.setDescription("This object represents, whether the Cisco Unified Border Element (CUBE) is enabled on the device or not. The value 'true' means that the CUBE feature is enabled on the device. The value 'false' means that the CUBE feature is disabled.")
_CubeVersion_Type = SnmpAdminString
_CubeVersion_Object = MibScalar
cubeVersion = _CubeVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 0, 2),
    _CubeVersion_Type()
)
cubeVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cubeVersion.setStatus("current")
if mibBuilder.loadTexts:
    cubeVersion.setDescription("This object represents the version of Cisco Unified Border Element on the device.")


class _CubeTotalSessionAllowed_Type(Unsigned32):
    """Custom type cubeTotalSessionAllowed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 999999),
    )


_CubeTotalSessionAllowed_Type.__name__ = "Unsigned32"
_CubeTotalSessionAllowed_Object = MibScalar
cubeTotalSessionAllowed = _CubeTotalSessionAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 0, 3),
    _CubeTotalSessionAllowed_Type()
)
cubeTotalSessionAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cubeTotalSessionAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cubeTotalSessionAllowed.setUnits("session")
if mibBuilder.loadTexts:
    cubeTotalSessionAllowed.setDescription("This object provides the total number of CUBE session allowed on the device. The value zero means no sessions are allowed with CUBE.")
_CiscoUbeMIBConform_ObjectIdentity = ObjectIdentity
ciscoUbeMIBConform = _CiscoUbeMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 1)
)
_CiscoUbeMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoUbeMIBCompliances = _CiscoUbeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 1, 1)
)
_CiscoUbeMIBGroups_ObjectIdentity = ObjectIdentity
ciscoUbeMIBGroups = _CiscoUbeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 1, 2)
)

# Managed Objects groups

ciscoUbeMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 1, 2, 1)
)
ciscoUbeMIBGroup.setObjects(
      *(("CISCO-UBE-MIB", "cubeEnabled"),
        ("CISCO-UBE-MIB", "cubeVersion"),
        ("CISCO-UBE-MIB", "cubeTotalSessionAllowed"))
)
if mibBuilder.loadTexts:
    ciscoUbeMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUbeMIBGroup.setDescription("A collection of objects which provides the capabilities of the CUBE feature.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCubeMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 764, 1, 1, 1)
)
ciscoCubeMIBCompliance.setObjects(
    ("CISCO-UBE-MIB", "ciscoUbeMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoCubeMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCubeMIBCompliance.setDescription("The compliance statement for Cisco Unified Border Element (CUBE) MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-UBE-MIB",
    **{"ciscoUbeMIB": ciscoUbeMIB,
       "ciscoUbeMIBObjects": ciscoUbeMIBObjects,
       "cubeEnabled": cubeEnabled,
       "cubeVersion": cubeVersion,
       "cubeTotalSessionAllowed": cubeTotalSessionAllowed,
       "ciscoUbeMIBConform": ciscoUbeMIBConform,
       "ciscoUbeMIBCompliances": ciscoUbeMIBCompliances,
       "ciscoCubeMIBCompliance": ciscoCubeMIBCompliance,
       "ciscoUbeMIBGroups": ciscoUbeMIBGroups,
       "ciscoUbeMIBGroup": ciscoUbeMIBGroup}
)

# SNMP MIB module (CISCO-IETF-VPLS-BGP-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-VPLS-BGP-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:25 2026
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

(cvplsConfigIndex,
 cvplsPwBindIndex) = mibBuilder.importSymbols(
    "CISCO-IETF-VPLS-GENERIC-MIB",
    "cvplsConfigIndex",
    "cvplsPwBindIndex")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIetfVplsBgpExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 140)
)
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIB.setRevisions(
        ("2008-10-24 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIB.setLastUpdated("200810240000Z")
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l2vpn@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIB.setDescription("This MIB module enables the use of any underlying Pseudo Wire network. This MIB extends the MIB module published in the RFC 4188 to manage object definitions for BGP signalled VPLS. GLOSSARY PE The term PE refers to Provider-Edge devices. Pseudo Wire An emulation of a native service over a Packet Switched Network. RD (Route Distinguisher) They are used to create VPN-IPv4 addresses, as specified in [RFC4364]. RT (Route Target) A Route Target attribute can be thought of as identifying a set of sites. More description specified in [RFC4364]. u-PE A Layer 2 PE device used for Layer 2 aggregation. The notion of u-PE is described further in [RFC4761]. VE The term VE refers to a VPLS Edge device, which could be either a PE or a u-PE. VPLS Virtual private LAN service. A type of layer 2 VPN.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiVplsBgpExtRouteDistinguisher(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents a Route Distinguisher. Please refer to RFC 4364 for more details about the Route Distinguisher. Please refer to draft-ietf-l2vpn-vpls-bgp-08 on the use of a Route Distinguisher for a VPLS."
    if mibBuilder.loadTexts:
        reference = "[RFC4364]"


class CiVplsBgpExtRouteTarget(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents a Route Target. Please refer to RFC 4364 for more details about the Route Target. Please refer to draft-ietf-l2vpn-vpls-bgp-08 on the use of a Route Target for a VPLS."
    if mibBuilder.loadTexts:
        reference = "[RFC4364]"


class CiVplsBgpExtRouteTargetType(TextualConvention, Integer32):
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
        *(("import", 1),
          ("export", 2),
          ("both", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention represents the type of a route target usage. Route targets can be specified to be imported, exported, or both."
    if mibBuilder.loadTexts:
        reference = "[RFC 4364]"


class CiVplsBgpExtVEID(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This textual convention represents a VE id."


# MIB Managed Objects in the order of their OIDs

_CiscoIetfVplsBgpExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIetfVplsBgpExtMIBNotifs = _CiscoIetfVplsBgpExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 0)
)
_CiscoIetfVplsBgpExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfVplsBgpExtMIBObjects = _CiscoIetfVplsBgpExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1)
)
_CiVplsBgpExtConfigTable_Object = MibTable
ciVplsBgpExtConfigTable = _CiVplsBgpExtConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 1)
)
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigTable.setDescription("This table specifies information for configuring and monitoring BGP-specific parameters for VPLS. A row is automatically created when a VPLS is configured using BGP signalling. None of the read-write objects values can be changed when cvplsConfigRowStatus is in the active(1) state. Changes are allowed when the cvplsConfigRowStatus is in notInService(2) or notReady(3) states only. If the operator need to change one of the values for an active row the cvplsConfigRowStatus should be first changed to notInService(2), the objects may be changed now, and later to active(1) in order to re-initiate the signaling process with the new values in effect.")
_CiVplsBgpExtConfigEntry_Object = MibTableRow
ciVplsBgpExtConfigEntry = _CiVplsBgpExtConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 1, 1)
)
ciVplsBgpExtConfigEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
)
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigEntry.setDescription("Each Entry represents a conceptual row in ciVplsBgpExtConfigTable and provides the information about BGP-specific information for VPLS in a packet network.")


class _CiVplsBgpExtConfigRouteDistinguisher_Type(CiVplsBgpExtRouteDistinguisher):
    """Custom type ciVplsBgpExtConfigRouteDistinguisher based on CiVplsBgpExtRouteDistinguisher"""
    defaultValue = OctetString("")


_CiVplsBgpExtConfigRouteDistinguisher_Type.__name__ = "CiVplsBgpExtRouteDistinguisher"
_CiVplsBgpExtConfigRouteDistinguisher_Object = MibTableColumn
ciVplsBgpExtConfigRouteDistinguisher = _CiVplsBgpExtConfigRouteDistinguisher_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 1, 1, 1),
    _CiVplsBgpExtConfigRouteDistinguisher_Type()
)
ciVplsBgpExtConfigRouteDistinguisher.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigRouteDistinguisher.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigRouteDistinguisher.setDescription("This object represents the Route Distingiusher for this VPLS.")


class _CiVplsBgpExtConfigVERangeSize_Type(Unsigned32):
    """Custom type ciVplsBgpExtConfigVERangeSize based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiVplsBgpExtConfigVERangeSize_Type.__name__ = "Unsigned32"
_CiVplsBgpExtConfigVERangeSize_Object = MibTableColumn
ciVplsBgpExtConfigVERangeSize = _CiVplsBgpExtConfigVERangeSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 1, 1, 4),
    _CiVplsBgpExtConfigVERangeSize_Type()
)
ciVplsBgpExtConfigVERangeSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigVERangeSize.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigVERangeSize.setDescription("This object represents the size of the range of VE identifiers in this VPLS. This number controls the size of the label block advertised for this VE by the PE. A value of 0 indicates that the range is not configured and the PE derives the range value from received advertisements from other PEs.")
_CivplsBgpExtRTTable_Object = MibTable
civplsBgpExtRTTable = _CivplsBgpExtRTTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 2)
)
if mibBuilder.loadTexts:
    civplsBgpExtRTTable.setStatus("current")
if mibBuilder.loadTexts:
    civplsBgpExtRTTable.setDescription("This table specifies information for the list of RTs imported or exported by BGP during auto-discovery of VPLS.")
_CivplsBgpExtRTEntry_Object = MibTableRow
civplsBgpExtRTEntry = _CivplsBgpExtRTEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 2, 1)
)
civplsBgpExtRTEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
    (0, "CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRTType"),
    (0, "CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRT"),
)
if mibBuilder.loadTexts:
    civplsBgpExtRTEntry.setStatus("current")
if mibBuilder.loadTexts:
    civplsBgpExtRTEntry.setDescription("Each Entry represents a conceptual row in civplsBgpExtRTTable and provides the information about the value of the RT being used by BGP. Depending on the value of civplsBgpExtRTType, an RT might be exported or imported or both. Every VPLS, which uses auto-discovery for finding peer nodes, can import and export multiple RTs. This representation allows support for hierarchical VPLS. A row is created by the operator or agent prior to autodiscovery.")
_CiVplsBgpExtRTType_Type = CiVplsBgpExtRouteTargetType
_CiVplsBgpExtRTType_Object = MibTableColumn
ciVplsBgpExtRTType = _CiVplsBgpExtRTType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 2, 1, 1),
    _CiVplsBgpExtRTType_Type()
)
ciVplsBgpExtRTType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTType.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTType.setDescription("This object represents the type of a RT usage. RTs can be specified to be imported, exported, or both.")


class _CiVplsBgpExtRT_Type(CiVplsBgpExtRouteTarget):
    """Custom type ciVplsBgpExtRT based on CiVplsBgpExtRouteTarget"""
    subtypeSpec = CiVplsBgpExtRouteTarget.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CiVplsBgpExtRT_Type.__name__ = "CiVplsBgpExtRouteTarget"
_CiVplsBgpExtRT_Object = MibTableColumn
ciVplsBgpExtRT = _CiVplsBgpExtRT_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 2, 1, 2),
    _CiVplsBgpExtRT_Type()
)
ciVplsBgpExtRT.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtRT.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtRT.setDescription("The RT associated with the VPLS service.")


class _CiVplsBgpExtRTStorageType_Type(StorageType):
    """Custom type ciVplsBgpExtRTStorageType based on StorageType"""
    defaultValue = 2


_CiVplsBgpExtRTStorageType_Type.__name__ = "StorageType"
_CiVplsBgpExtRTStorageType_Object = MibTableColumn
ciVplsBgpExtRTStorageType = _CiVplsBgpExtRTStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 2, 1, 3),
    _CiVplsBgpExtRTStorageType_Type()
)
ciVplsBgpExtRTStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTStorageType.setDescription("This object indicates the storage type for this row.")
_CiVplsBgpExtRTRowStatus_Type = RowStatus
_CiVplsBgpExtRTRowStatus_Object = MibTableColumn
ciVplsBgpExtRTRowStatus = _CiVplsBgpExtRTRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 2, 1, 4),
    _CiVplsBgpExtRTRowStatus_Type()
)
ciVplsBgpExtRTRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified.")
_CiVplsBgpExtVETable_Object = MibTable
ciVplsBgpExtVETable = _CiVplsBgpExtVETable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3)
)
if mibBuilder.loadTexts:
    ciVplsBgpExtVETable.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVETable.setDescription("This table associates VPLS Edge devices to a VPLS. The VEs assigned to a VPLS can be configured on a PE. This table has an expansion dependant relationship with cvplsConfigTable. For each row identified by cvplsConfigIndex, there may exist one or more rows in this table. ciVplsBgpExtVEId is the expansion index. None of the read-create objects values can be changed when ciVplsBgpExtVERowStatus is in the active(1) state. Changes are allowed when the ciVplsBgpExtVERowStatus is in notInService(2) or notReady(3) states only. If the operator need to change one of the values for an active row the ciVplsBgpExtVERowStatus should be first changed to notInService(2), the objects may be changed now, and later to active(1) in order to re-initiate the signaling process with the new values in effect.")
_CiVplsBgpExtVEEntry_Object = MibTableRow
ciVplsBgpExtVEEntry = _CiVplsBgpExtVEEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3, 1)
)
ciVplsBgpExtVEEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
    (0, "CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtVEId"),
)
if mibBuilder.loadTexts:
    ciVplsBgpExtVEEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEEntry.setDescription("Each Entry represents a conceptual row in ciVplsBgpExtVETable and provides the information about VPLS Edge devices.")
_CiVplsBgpExtVEId_Type = CiVplsBgpExtVEID
_CiVplsBgpExtVEId_Object = MibTableColumn
ciVplsBgpExtVEId = _CiVplsBgpExtVEId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3, 1, 1),
    _CiVplsBgpExtVEId_Type()
)
ciVplsBgpExtVEId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEId.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEId.setDescription("This object identifies a VE associated with a VPLS.")


class _CiVplsBgpExtVEName_Type(SnmpAdminString):
    """Custom type ciVplsBgpExtVEName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CiVplsBgpExtVEName_Type.__name__ = "SnmpAdminString"
_CiVplsBgpExtVEName_Object = MibTableColumn
ciVplsBgpExtVEName = _CiVplsBgpExtVEName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3, 1, 2),
    _CiVplsBgpExtVEName_Type()
)
ciVplsBgpExtVEName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEName.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEName.setDescription("This object represents the name of the site or u-PE associated with this VE.")


class _CiVplsBgpExtVEPreference_Type(Unsigned32):
    """Custom type ciVplsBgpExtVEPreference based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CiVplsBgpExtVEPreference_Type.__name__ = "Unsigned32"
_CiVplsBgpExtVEPreference_Object = MibTableColumn
ciVplsBgpExtVEPreference = _CiVplsBgpExtVEPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3, 1, 3),
    _CiVplsBgpExtVEPreference_Type()
)
ciVplsBgpExtVEPreference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEPreference.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEPreference.setDescription("This object represents the preference of the VE if the site is multi-homed and VE Id is used.")


class _CiVplsBgpExtVEStorageType_Type(StorageType):
    """Custom type ciVplsBgpExtVEStorageType based on StorageType"""
    defaultValue = 2


_CiVplsBgpExtVEStorageType_Type.__name__ = "StorageType"
_CiVplsBgpExtVEStorageType_Object = MibTableColumn
ciVplsBgpExtVEStorageType = _CiVplsBgpExtVEStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3, 1, 5),
    _CiVplsBgpExtVEStorageType_Type()
)
ciVplsBgpExtVEStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEStorageType.setDescription("This object indicates the storage type for this row.")
_CiVplsBgpExtVERowStatus_Type = RowStatus
_CiVplsBgpExtVERowStatus_Object = MibTableColumn
ciVplsBgpExtVERowStatus = _CiVplsBgpExtVERowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 3, 1, 6),
    _CiVplsBgpExtVERowStatus_Type()
)
ciVplsBgpExtVERowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciVplsBgpExtVERowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVERowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified.")
_CiVplsBgpExtPwBindTable_Object = MibTable
ciVplsBgpExtPwBindTable = _CiVplsBgpExtPwBindTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 4)
)
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindTable.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindTable.setDescription("This table provides BGP-specific information for an association between a VPLS and the corresponding Pseudo Wires. A service can have more than one Pseudo Wire association. Pseudo Wires are defined in the cpwvcTable. Each row represents an association between a VPLS instance and one or more Pseudo Wires defined in the cpwVcTable in CISCO-IETF-PW-MIB. An Entry in this table in instantiated only when BGP signalling is used to configure VPLS.")
_CiVplsBgpExtPwBindEntry_Object = MibTableRow
ciVplsBgpExtPwBindEntry = _CiVplsBgpExtPwBindEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 4, 1)
)
ciVplsBgpExtPwBindEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindIndex"),
)
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindEntry.setDescription("Each Entry represents a conceptual row in ciVplsBgpExtPwBindTable and provides the information about BGP-specific information for an association between a VPLS and the corresponding Pseudo Wires.")
_CiVplsBgpExtPwBindLocalVEId_Type = CiVplsBgpExtVEID
_CiVplsBgpExtPwBindLocalVEId_Object = MibTableColumn
ciVplsBgpExtPwBindLocalVEId = _CiVplsBgpExtPwBindLocalVEId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 4, 1, 1),
    _CiVplsBgpExtPwBindLocalVEId_Type()
)
ciVplsBgpExtPwBindLocalVEId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindLocalVEId.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindLocalVEId.setDescription("This object represents the local VE this Pseudo Wire is associated with.")
_CiVplsBgpExtPwBindRemoteVEId_Type = CiVplsBgpExtVEID
_CiVplsBgpExtPwBindRemoteVEId_Object = MibTableColumn
ciVplsBgpExtPwBindRemoteVEId = _CiVplsBgpExtPwBindRemoteVEId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 1, 4, 1, 2),
    _CiVplsBgpExtPwBindRemoteVEId_Type()
)
ciVplsBgpExtPwBindRemoteVEId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindRemoteVEId.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindRemoteVEId.setDescription("This object represents the remote VE this Pseudo Wire is associated with.")
_CiscoIetfVplsBgpExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoIetfVplsBgpExtMIBConform = _CiscoIetfVplsBgpExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2)
)
_CiscoIetfVplsBgpExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIetfVplsBgpExtMIBCompliances = _CiscoIetfVplsBgpExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 1)
)
_CiscoIetfVplsBgpExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIetfVplsBgpExtMIBGroups = _CiscoIetfVplsBgpExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 2)
)

# Managed Objects groups

ciVplsBgpExtConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 2, 1)
)
ciVplsBgpExtConfigGroup.setObjects(
      *(("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtConfigRouteDistinguisher"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtConfigVERangeSize"))
)
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtConfigGroup.setDescription("This group of objects help to configure L2VPN VPLS using BGP.")

ciVplsBgpExtRTGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 2, 2)
)
ciVplsBgpExtRTGroup.setObjects(
      *(("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRTType"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRT"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRTStorageType"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRTRowStatus"))
)
if mibBuilder.loadTexts:
    ciVplsBgpExtRTGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtRTGroup.setDescription("The group of objects help to manage RTs for L2VPN VPLS using BGP.")

ciVplsBgpExtVEGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 2, 3)
)
ciVplsBgpExtVEGroup.setObjects(
      *(("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtVEName"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtVEPreference"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtVERowStatus"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtVEStorageType"))
)
if mibBuilder.loadTexts:
    ciVplsBgpExtVEGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtVEGroup.setDescription("The group of objects help to manage VE devices for L2VPN VPLS using BGP.")

ciVplsBgpExtPwBindGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 2, 4)
)
ciVplsBgpExtPwBindGroup.setObjects(
      *(("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtPwBindLocalVEId"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtPwBindRemoteVEId"))
)
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciVplsBgpExtPwBindGroup.setDescription("The group of objects help to manage Pseudo Wires for L2VPN VPLS using BGP.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIetfVplsBgpExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 140, 2, 1, 1)
)
ciscoIetfVplsBgpExtMIBCompliance.setObjects(
      *(("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtConfigGroup"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtRTGroup"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtVEGroup"),
        ("CISCO-IETF-VPLS-BGP-EXT-MIB", "ciVplsBgpExtPwBindGroup"))
)
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIetfVplsBgpExtMIBCompliance.setDescription("Compliance statement for the entities that implement the ciscoIetfVplsBgpExtMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-VPLS-BGP-EXT-MIB",
    **{"CiVplsBgpExtRouteDistinguisher": CiVplsBgpExtRouteDistinguisher,
       "CiVplsBgpExtRouteTarget": CiVplsBgpExtRouteTarget,
       "CiVplsBgpExtRouteTargetType": CiVplsBgpExtRouteTargetType,
       "CiVplsBgpExtVEID": CiVplsBgpExtVEID,
       "ciscoIetfVplsBgpExtMIB": ciscoIetfVplsBgpExtMIB,
       "ciscoIetfVplsBgpExtMIBNotifs": ciscoIetfVplsBgpExtMIBNotifs,
       "ciscoIetfVplsBgpExtMIBObjects": ciscoIetfVplsBgpExtMIBObjects,
       "ciVplsBgpExtConfigTable": ciVplsBgpExtConfigTable,
       "ciVplsBgpExtConfigEntry": ciVplsBgpExtConfigEntry,
       "ciVplsBgpExtConfigRouteDistinguisher": ciVplsBgpExtConfigRouteDistinguisher,
       "ciVplsBgpExtConfigVERangeSize": ciVplsBgpExtConfigVERangeSize,
       "civplsBgpExtRTTable": civplsBgpExtRTTable,
       "civplsBgpExtRTEntry": civplsBgpExtRTEntry,
       "ciVplsBgpExtRTType": ciVplsBgpExtRTType,
       "ciVplsBgpExtRT": ciVplsBgpExtRT,
       "ciVplsBgpExtRTStorageType": ciVplsBgpExtRTStorageType,
       "ciVplsBgpExtRTRowStatus": ciVplsBgpExtRTRowStatus,
       "ciVplsBgpExtVETable": ciVplsBgpExtVETable,
       "ciVplsBgpExtVEEntry": ciVplsBgpExtVEEntry,
       "ciVplsBgpExtVEId": ciVplsBgpExtVEId,
       "ciVplsBgpExtVEName": ciVplsBgpExtVEName,
       "ciVplsBgpExtVEPreference": ciVplsBgpExtVEPreference,
       "ciVplsBgpExtVEStorageType": ciVplsBgpExtVEStorageType,
       "ciVplsBgpExtVERowStatus": ciVplsBgpExtVERowStatus,
       "ciVplsBgpExtPwBindTable": ciVplsBgpExtPwBindTable,
       "ciVplsBgpExtPwBindEntry": ciVplsBgpExtPwBindEntry,
       "ciVplsBgpExtPwBindLocalVEId": ciVplsBgpExtPwBindLocalVEId,
       "ciVplsBgpExtPwBindRemoteVEId": ciVplsBgpExtPwBindRemoteVEId,
       "ciscoIetfVplsBgpExtMIBConform": ciscoIetfVplsBgpExtMIBConform,
       "ciscoIetfVplsBgpExtMIBCompliances": ciscoIetfVplsBgpExtMIBCompliances,
       "ciscoIetfVplsBgpExtMIBCompliance": ciscoIetfVplsBgpExtMIBCompliance,
       "ciscoIetfVplsBgpExtMIBGroups": ciscoIetfVplsBgpExtMIBGroups,
       "ciVplsBgpExtConfigGroup": ciVplsBgpExtConfigGroup,
       "ciVplsBgpExtRTGroup": ciVplsBgpExtRTGroup,
       "ciVplsBgpExtVEGroup": ciVplsBgpExtVEGroup,
       "ciVplsBgpExtPwBindGroup": ciVplsBgpExtPwBindGroup}
)

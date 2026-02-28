# SNMP MIB module (MPLS-VPN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-VPN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:00 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 experimental,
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
    "experimental",
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

mplsVpnMIB = ModuleIdentity(
    (1, 3, 6, 1, 3, 118)
)
if mibBuilder.loadTexts:
    mplsVpnMIB.setRevisions(
        ("2001-10-15 12:00",
         "2001-10-05 12:00",
         "2001-07-17 12:00",
         "2001-07-10 12:00",
         "2001-06-19 12:00",
         "2001-05-30 12:00",
         "2000-09-30 12:00")
    )
if mibBuilder.loadTexts:
    mplsVpnMIB.setLastUpdated("200110151200Z")
if mibBuilder.loadTexts:
    mplsVpnMIB.setOrganization("Provider Provisioned Virtual Private Networks Working Group.")
if mibBuilder.loadTexts:
    mplsVpnMIB.setContactInfo(" Thomas D. Nadeau tnadeau@cisco.com Luyuan Fang luyuanfang@att.com Stephen Brannon Fabio M. Chiussi fabio@bell-labs.com Joseph Dube jdube@avici.com Martin Tatham martin.tatham@bt.com Harmen van der Linde hvdl@att.com Comments and discussion to ppvpn@ietf.org")
if mibBuilder.loadTexts:
    mplsVpnMIB.setDescription("This MIB contains managed object definitions for the Multiprotocol Label Switching (MPLS)/Border Gateway Protocol (BGP) Virtual Private Networks (VPNs) as defined in : Rosen, E., Viswanathan, A., and R. Callon, Multiprotocol Label Switching Architecture, RFC3031, January 2001.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MplsVpnId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )

    if mibBuilder.loadTexts:
        description = "An identifier that is assigned to each MPLS/BGP VPN and is used to uniquely identify it. This is assigned by the system operator or NMS and SHOULD be unique throughout the MPLS domain. If this is the case, then this identifier can then be used at any LSR within a specific MPLS domain to identify this MPLS/BGP VPN. It may also be possible to preserve the uniqueness of this identifier across MPLS domain boundaries, in which case this identifier can then be used to uniquely identify MPLS/BGP VPNs on a more global basis."
    if mibBuilder.loadTexts:
        reference = "RFC 2685 [VPN-RFC2685] Fox B., et al, 'Virtual Private Networks Identifier', September 1999."


class MplsVpnRouteDistinguisher(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )

    if mibBuilder.loadTexts:
        description = "Syntax for a route distinguisher and route target."


# MIB Managed Objects in the order of their OIDs

_MplsVpnNotifications_ObjectIdentity = ObjectIdentity
mplsVpnNotifications = _MplsVpnNotifications_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 0)
)
_MplsVpnObjects_ObjectIdentity = ObjectIdentity
mplsVpnObjects = _MplsVpnObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 1)
)
_MplsVpnScalars_ObjectIdentity = ObjectIdentity
mplsVpnScalars = _MplsVpnScalars_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 1, 1)
)
_MplsVpnConfiguredVrfs_Type = Unsigned32
_MplsVpnConfiguredVrfs_Object = MibScalar
mplsVpnConfiguredVrfs = _MplsVpnConfiguredVrfs_Object(
    (1, 3, 6, 1, 3, 118, 1, 1, 1),
    _MplsVpnConfiguredVrfs_Type()
)
mplsVpnConfiguredVrfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnConfiguredVrfs.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnConfiguredVrfs.setDescription("The number of VRFs which are configured on this node.")
_MplsVpnActiveVrfs_Type = Unsigned32
_MplsVpnActiveVrfs_Object = MibScalar
mplsVpnActiveVrfs = _MplsVpnActiveVrfs_Object(
    (1, 3, 6, 1, 3, 118, 1, 1, 2),
    _MplsVpnActiveVrfs_Type()
)
mplsVpnActiveVrfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnActiveVrfs.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnActiveVrfs.setDescription("The number of VRFs which are active on this node. That is, those VRFs whose corresponding mplsVpnVrfOperStatus object value is equal to operational (1).")
_MplsVpnConnectedInterfaces_Type = Unsigned32
_MplsVpnConnectedInterfaces_Object = MibScalar
mplsVpnConnectedInterfaces = _MplsVpnConnectedInterfaces_Object(
    (1, 3, 6, 1, 3, 118, 1, 1, 3),
    _MplsVpnConnectedInterfaces_Type()
)
mplsVpnConnectedInterfaces.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnConnectedInterfaces.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnConnectedInterfaces.setDescription("Total number of interfaces connected to a VRF.")


class _MplsVpnNotificationEnable_Type(TruthValue):
    """Custom type mplsVpnNotificationEnable based on TruthValue"""
    defaultValue = 2


_MplsVpnNotificationEnable_Type.__name__ = "TruthValue"
_MplsVpnNotificationEnable_Object = MibScalar
mplsVpnNotificationEnable = _MplsVpnNotificationEnable_Object(
    (1, 3, 6, 1, 3, 118, 1, 1, 4),
    _MplsVpnNotificationEnable_Type()
)
mplsVpnNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsVpnNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnNotificationEnable.setDescription("If this object is true, then it enables the generation of all notifications defined in this MIB.")
_MplsVpnVrfConfMaxPossibleRoutes_Type = Unsigned32
_MplsVpnVrfConfMaxPossibleRoutes_Object = MibScalar
mplsVpnVrfConfMaxPossibleRoutes = _MplsVpnVrfConfMaxPossibleRoutes_Object(
    (1, 3, 6, 1, 3, 118, 1, 1, 5),
    _MplsVpnVrfConfMaxPossibleRoutes_Type()
)
mplsVpnVrfConfMaxPossibleRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfConfMaxPossibleRoutes.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfMaxPossibleRoutes.setDescription("Denotes maximum number of routes which the device will allow all VRFs jointly to hold. If this value is set to 0, this indicates that the device is unable to determine the absolute maximum. In this case, the configured maximum MAY not actually be allowed by the device.")
_MplsVpnConf_ObjectIdentity = ObjectIdentity
mplsVpnConf = _MplsVpnConf_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 1, 2)
)
_MplsVpnInterfaceConfTable_Object = MibTable
mplsVpnInterfaceConfTable = _MplsVpnInterfaceConfTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1)
)
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfTable.setDescription("This table specifies per-interface MPLS capability and associated information.")
_MplsVpnInterfaceConfEntry_Object = MibTableRow
mplsVpnInterfaceConfEntry = _MplsVpnInterfaceConfEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1)
)
mplsVpnInterfaceConfEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "MPLS-VPN-MIB", "mplsVpnInterfaceConfIndex"),
)
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfEntry.setDescription("An entry in this table is created by an LSR for every interface capable of supporting MPLS/BGP VPN. Each entry in this table is meant to correspond to an entry in the Interfaces Table.")
_MplsVpnInterfaceConfIndex_Type = InterfaceIndex
_MplsVpnInterfaceConfIndex_Object = MibTableColumn
mplsVpnInterfaceConfIndex = _MplsVpnInterfaceConfIndex_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1, 1),
    _MplsVpnInterfaceConfIndex_Type()
)
mplsVpnInterfaceConfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfIndex.setReference("RFC 2233 - The Interfaces Group MIB using SMIv2, McCloghrie, K., and F. Kastenholtz, Nov. 1997")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfIndex.setDescription("This is a unique index for an entry in the MplsVPNInterfaceConfTable. A non-zero index for an entry indicates the ifIndex for the corresponding interface entry in the MPLS-VPN-layer in the ifTable. Note that this table does not necessarily correspond one-to-one with all entries in the Interface MIB having an ifType of MPLS-layer; rather, only those which are enabled for MPLS/BGP VPN functionality.")


class _MplsVpnInterfaceLabelEdgeType_Type(Integer32):
    """Custom type mplsVpnInterfaceLabelEdgeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("providerEdge", 1),
          ("customerEdge", 2))
    )


_MplsVpnInterfaceLabelEdgeType_Type.__name__ = "Integer32"
_MplsVpnInterfaceLabelEdgeType_Object = MibTableColumn
mplsVpnInterfaceLabelEdgeType = _MplsVpnInterfaceLabelEdgeType_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1, 2),
    _MplsVpnInterfaceLabelEdgeType_Type()
)
mplsVpnInterfaceLabelEdgeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnInterfaceLabelEdgeType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceLabelEdgeType.setDescription("Either the providerEdge(0) (PE) or customerEdge(1) (CE) bit MUST be set.")


class _MplsVpnInterfaceVpnClassification_Type(Integer32):
    """Custom type mplsVpnInterfaceVpnClassification based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("carrierOfCarrier", 1),
          ("enterprise", 2),
          ("interProvider", 3))
    )


_MplsVpnInterfaceVpnClassification_Type.__name__ = "Integer32"
_MplsVpnInterfaceVpnClassification_Object = MibTableColumn
mplsVpnInterfaceVpnClassification = _MplsVpnInterfaceVpnClassification_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1, 3),
    _MplsVpnInterfaceVpnClassification_Type()
)
mplsVpnInterfaceVpnClassification.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnInterfaceVpnClassification.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceVpnClassification.setDescription("Denotes whether this link participates in a carrier-of-carrier's, enterprise, or inter-provider scenario.")


class _MplsVpnInterfaceVpnRouteDistProtocol_Type(Bits):
    """Custom type mplsVpnInterfaceVpnRouteDistProtocol based on Bits"""
    namedValues = NamedValues(
        *(("dummy", 0),
          ("none", 1),
          ("bgp", 2),
          ("ospf", 3),
          ("rip", 4),
          ("isis", 5),
          ("other", 6))
    )

_MplsVpnInterfaceVpnRouteDistProtocol_Type.__name__ = "Bits"
_MplsVpnInterfaceVpnRouteDistProtocol_Object = MibTableColumn
mplsVpnInterfaceVpnRouteDistProtocol = _MplsVpnInterfaceVpnRouteDistProtocol_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1, 4),
    _MplsVpnInterfaceVpnRouteDistProtocol_Type()
)
mplsVpnInterfaceVpnRouteDistProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnInterfaceVpnRouteDistProtocol.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceVpnRouteDistProtocol.setDescription("Denotes the route distribution protocol across the PE-CE link. Note that more than one routing protocol may be enabled at the same time.")
_MplsVpnInterfaceConfStorageType_Type = StorageType
_MplsVpnInterfaceConfStorageType_Object = MibTableColumn
mplsVpnInterfaceConfStorageType = _MplsVpnInterfaceConfStorageType_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1, 5),
    _MplsVpnInterfaceConfStorageType_Type()
)
mplsVpnInterfaceConfStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfStorageType.setDescription("The storage type for this entry.")
_MplsVpnInterfaceConfRowStatus_Type = RowStatus
_MplsVpnInterfaceConfRowStatus_Object = MibTableColumn
mplsVpnInterfaceConfRowStatus = _MplsVpnInterfaceConfRowStatus_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 1, 1, 6),
    _MplsVpnInterfaceConfRowStatus_Type()
)
mplsVpnInterfaceConfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceConfRowStatus.setDescription("The row status for this entry. This value is used to create a row in this table, signifying that the specified interface is to be associated with the specified interface. If this operation succeeds, the interface will have been associated, otherwise the agent would not allow the association. If the agent only allows read-only operations on this table, it will create entries in this table as they are created.")
_MplsVpnVrfTable_Object = MibTable
mplsVpnVrfTable = _MplsVpnVrfTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2)
)
if mibBuilder.loadTexts:
    mplsVpnVrfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfTable.setDescription("This table specifies per-interface MPLS/BGP VPN VRF Table capability and associated information. Entries in this table define VRF routing instances associated with MPLS/VPN interfaces. Note that multiple interfaces can belong to the same VRF instance. The collection of all VRF instances comprises an actual VPN.")
_MplsVpnVrfEntry_Object = MibTableRow
mplsVpnVrfEntry = _MplsVpnVrfEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1)
)
mplsVpnVrfEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
)
if mibBuilder.loadTexts:
    mplsVpnVrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfEntry.setDescription("An entry in this table is created by an LSR for every VRF capable of supporting MPLS/BGP VPN. The indexing provides an ordering of VRFs per-VPN interface.")
_MplsVpnVrfName_Type = MplsVpnId
_MplsVpnVrfName_Object = MibTableColumn
mplsVpnVrfName = _MplsVpnVrfName_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 1),
    _MplsVpnVrfName_Type()
)
mplsVpnVrfName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfName.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfName.setReference("RFC 2685 [VPN-RFC2685] Fox B., et al, `Virtual Private Networks Identifier`, September 1999.")
if mibBuilder.loadTexts:
    mplsVpnVrfName.setDescription("The human-readable name of this VPN. This MAY be equivalent to the RFC2685 VPN-ID.")
_MplsVpnVrfDescription_Type = SnmpAdminString
_MplsVpnVrfDescription_Object = MibTableColumn
mplsVpnVrfDescription = _MplsVpnVrfDescription_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 2),
    _MplsVpnVrfDescription_Type()
)
mplsVpnVrfDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfDescription.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfDescription.setDescription("The human-readable description of this VRF.")
_MplsVpnVrfRouteDistinguisher_Type = MplsVpnRouteDistinguisher
_MplsVpnVrfRouteDistinguisher_Object = MibTableColumn
mplsVpnVrfRouteDistinguisher = _MplsVpnVrfRouteDistinguisher_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 3),
    _MplsVpnVrfRouteDistinguisher_Type()
)
mplsVpnVrfRouteDistinguisher.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteDistinguisher.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteDistinguisher.setDescription("The route distinguisher for this VRF.")
_MplsVpnVrfCreationTime_Type = TimeStamp
_MplsVpnVrfCreationTime_Object = MibTableColumn
mplsVpnVrfCreationTime = _MplsVpnVrfCreationTime_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 4),
    _MplsVpnVrfCreationTime_Type()
)
mplsVpnVrfCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfCreationTime.setDescription("The time at which this VRF entry was created.")


class _MplsVpnVrfOperStatus_Type(Integer32):
    """Custom type mplsVpnVrfOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_MplsVpnVrfOperStatus_Type.__name__ = "Integer32"
_MplsVpnVrfOperStatus_Object = MibTableColumn
mplsVpnVrfOperStatus = _MplsVpnVrfOperStatus_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 5),
    _MplsVpnVrfOperStatus_Type()
)
mplsVpnVrfOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfOperStatus.setDescription("Denotes whether a VRF is operational or not. A VRF is up(1) when at least one interface associated with the VRF, which ifOperStatus is up(1). A VRF is down(2) when: a. There does not exist at least one interface whose ifOperStatus is up(1). b. There are no interfaces associated with the VRF.")
_MplsVpnVrfActiveInterfaces_Type = Unsigned32
_MplsVpnVrfActiveInterfaces_Object = MibTableColumn
mplsVpnVrfActiveInterfaces = _MplsVpnVrfActiveInterfaces_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 6),
    _MplsVpnVrfActiveInterfaces_Type()
)
mplsVpnVrfActiveInterfaces.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfActiveInterfaces.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfActiveInterfaces.setDescription("Total number of interfaces connected to this VRF with ifOperStatus = up(1). This counter should be incremented when: a. When the ifOperStatus of one of the connected interfaces changes from down(2) to up(1). b. When an interface with ifOperStatus = up(1) is connected to this VRF. This counter should be decremented when: a. When the ifOperStatus of one of the connected interfaces changes from up(1) to down(2). b. When one of the connected interfaces with ifOperStatus = up(1) gets disconnected from this VRF.")
_MplsVpnVrfAssociatedInterfaces_Type = Unsigned32
_MplsVpnVrfAssociatedInterfaces_Object = MibTableColumn
mplsVpnVrfAssociatedInterfaces = _MplsVpnVrfAssociatedInterfaces_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 7),
    _MplsVpnVrfAssociatedInterfaces_Type()
)
mplsVpnVrfAssociatedInterfaces.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfAssociatedInterfaces.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfAssociatedInterfaces.setDescription("Total number of interfaces connected to this VRF (independent of ifOperStatus type).")
_MplsVpnVrfConfMidRouteThreshold_Type = Unsigned32
_MplsVpnVrfConfMidRouteThreshold_Object = MibTableColumn
mplsVpnVrfConfMidRouteThreshold = _MplsVpnVrfConfMidRouteThreshold_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 8),
    _MplsVpnVrfConfMidRouteThreshold_Type()
)
mplsVpnVrfConfMidRouteThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfConfMidRouteThreshold.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfMidRouteThreshold.setDescription("Denotes mid-level water marker for the number of routes which this VRF may hold.")
_MplsVpnVrfConfHighRouteThreshold_Type = Unsigned32
_MplsVpnVrfConfHighRouteThreshold_Object = MibTableColumn
mplsVpnVrfConfHighRouteThreshold = _MplsVpnVrfConfHighRouteThreshold_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 9),
    _MplsVpnVrfConfHighRouteThreshold_Type()
)
mplsVpnVrfConfHighRouteThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfConfHighRouteThreshold.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfHighRouteThreshold.setDescription("Denotes high-level water marker for the number of routes which this VRF may hold.")
_MplsVpnVrfConfMaxRoutes_Type = Unsigned32
_MplsVpnVrfConfMaxRoutes_Object = MibTableColumn
mplsVpnVrfConfMaxRoutes = _MplsVpnVrfConfMaxRoutes_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 10),
    _MplsVpnVrfConfMaxRoutes_Type()
)
mplsVpnVrfConfMaxRoutes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfConfMaxRoutes.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfMaxRoutes.setDescription("Denotes maximum number of routes which this VRF is configured to hold. This value MUST be less than or equal to mplsVrfMaxPossibleRoutes unless it is set to 0.")
_MplsVpnVrfConfLastChanged_Type = TimeStamp
_MplsVpnVrfConfLastChanged_Object = MibTableColumn
mplsVpnVrfConfLastChanged = _MplsVpnVrfConfLastChanged_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 11),
    _MplsVpnVrfConfLastChanged_Type()
)
mplsVpnVrfConfLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfConfLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfLastChanged.setDescription("The value of sysUpTime at the time of the last change of this table entry, which includes changes of VRF parameters defined in this table or addition or deletion of interfaces associated with this VRF.")
_MplsVpnVrfConfRowStatus_Type = RowStatus
_MplsVpnVrfConfRowStatus_Object = MibTableColumn
mplsVpnVrfConfRowStatus = _MplsVpnVrfConfRowStatus_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 12),
    _MplsVpnVrfConfRowStatus_Type()
)
mplsVpnVrfConfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfConfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table.")
_MplsVpnVrfConfStorageType_Type = StorageType
_MplsVpnVrfConfStorageType_Object = MibTableColumn
mplsVpnVrfConfStorageType = _MplsVpnVrfConfStorageType_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 2, 1, 13),
    _MplsVpnVrfConfStorageType_Type()
)
mplsVpnVrfConfStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfConfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfConfStorageType.setDescription("The storage type for this entry.")
_MplsVpnVrfRouteTargetTable_Object = MibTable
mplsVpnVrfRouteTargetTable = _MplsVpnVrfRouteTargetTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3)
)
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetTable.setDescription("This table specifies per-VRF route target association. Each entry identifies a connectivity policy supported as part of a VPN.")
_MplsVpnVrfRouteTargetEntry_Object = MibTableRow
mplsVpnVrfRouteTargetEntry = _MplsVpnVrfRouteTargetEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3, 1)
)
mplsVpnVrfRouteTargetEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfRouteTargetIndex"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfRouteTargetType"),
)
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetEntry.setDescription(" An entry in this table is created by an LSR for each route target configured for a VRF supporting a MPLS/BGP VPN instance. The indexing provides an ordering per-VRF instance.")
_MplsVpnVrfRouteTargetIndex_Type = Unsigned32
_MplsVpnVrfRouteTargetIndex_Object = MibTableColumn
mplsVpnVrfRouteTargetIndex = _MplsVpnVrfRouteTargetIndex_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3, 1, 2),
    _MplsVpnVrfRouteTargetIndex_Type()
)
mplsVpnVrfRouteTargetIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetIndex.setDescription("Auxiliary index for route-targets configured for a particular VRF.")


class _MplsVpnVrfRouteTargetType_Type(Integer32):
    """Custom type mplsVpnVrfRouteTargetType based on Integer32"""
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


_MplsVpnVrfRouteTargetType_Type.__name__ = "Integer32"
_MplsVpnVrfRouteTargetType_Object = MibTableColumn
mplsVpnVrfRouteTargetType = _MplsVpnVrfRouteTargetType_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3, 1, 3),
    _MplsVpnVrfRouteTargetType_Type()
)
mplsVpnVrfRouteTargetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetType.setDescription("The route target export distribution type.")
_MplsVpnVrfRouteTarget_Type = MplsVpnRouteDistinguisher
_MplsVpnVrfRouteTarget_Object = MibTableColumn
mplsVpnVrfRouteTarget = _MplsVpnVrfRouteTarget_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3, 1, 4),
    _MplsVpnVrfRouteTarget_Type()
)
mplsVpnVrfRouteTarget.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTarget.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTarget.setDescription("The route target distribution policy.")
_MplsVpnVrfRouteTargetDescr_Type = DisplayString
_MplsVpnVrfRouteTargetDescr_Object = MibTableColumn
mplsVpnVrfRouteTargetDescr = _MplsVpnVrfRouteTargetDescr_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3, 1, 5),
    _MplsVpnVrfRouteTargetDescr_Type()
)
mplsVpnVrfRouteTargetDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetDescr.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetDescr.setDescription("Description of the route target.")
_MplsVpnVrfRouteTargetRowStatus_Type = RowStatus
_MplsVpnVrfRouteTargetRowStatus_Object = MibTableColumn
mplsVpnVrfRouteTargetRowStatus = _MplsVpnVrfRouteTargetRowStatus_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 3, 1, 6),
    _MplsVpnVrfRouteTargetRowStatus_Type()
)
mplsVpnVrfRouteTargetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetRowStatus.setDescription("Row status for this entry.")
_MplsVpnVrfBgpNbrAddrTable_Object = MibTable
mplsVpnVrfBgpNbrAddrTable = _MplsVpnVrfBgpNbrAddrTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4)
)
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrAddrTable.setDescription("Each entry in this table specifies a per-interface MPLS/EBGP neighbor.")
_MplsVpnVrfBgpNbrAddrEntry_Object = MibTableRow
mplsVpnVrfBgpNbrAddrEntry = _MplsVpnVrfBgpNbrAddrEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1)
)
mplsVpnVrfBgpNbrAddrEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "MPLS-VPN-MIB", "mplsVpnInterfaceConfIndex"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfBgpNbrIndex"),
)
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrAddrEntry.setDescription("An entry in this table is created by an LSR for every VRF capable of supporting MPLS/BGP VPN. The indexing provides an ordering of VRFs per-VPN interface.")
_MplsVpnVrfBgpNbrIndex_Type = Unsigned32
_MplsVpnVrfBgpNbrIndex_Object = MibTableColumn
mplsVpnVrfBgpNbrIndex = _MplsVpnVrfBgpNbrIndex_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1, 1),
    _MplsVpnVrfBgpNbrIndex_Type()
)
mplsVpnVrfBgpNbrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrIndex.setDescription("This is a unique tertiary index for an entry in the MplsVpnVrfBgpNbrAddrEntry Table.")


class _MplsVpnVrfBgpNbrRole_Type(Integer32):
    """Custom type mplsVpnVrfBgpNbrRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ce", 1),
          ("pe", 2))
    )


_MplsVpnVrfBgpNbrRole_Type.__name__ = "Integer32"
_MplsVpnVrfBgpNbrRole_Object = MibTableColumn
mplsVpnVrfBgpNbrRole = _MplsVpnVrfBgpNbrRole_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1, 2),
    _MplsVpnVrfBgpNbrRole_Type()
)
mplsVpnVrfBgpNbrRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrRole.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrRole.setDescription("Denotes the role played by this EBGP neighbor with respect to this VRF.")
_MplsVpnVrfBgpNbrType_Type = InetAddressType
_MplsVpnVrfBgpNbrType_Object = MibTableColumn
mplsVpnVrfBgpNbrType = _MplsVpnVrfBgpNbrType_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1, 3),
    _MplsVpnVrfBgpNbrType_Type()
)
mplsVpnVrfBgpNbrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrType.setDescription("Denotes the address family of the PE address.")
_MplsVpnVrfBgpNbrAddr_Type = InetAddress
_MplsVpnVrfBgpNbrAddr_Object = MibTableColumn
mplsVpnVrfBgpNbrAddr = _MplsVpnVrfBgpNbrAddr_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1, 4),
    _MplsVpnVrfBgpNbrAddr_Type()
)
mplsVpnVrfBgpNbrAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrAddr.setDescription("Denotes the EBGP neighbor address.")
_MplsVpnVrfBgpNbrRowStatus_Type = RowStatus
_MplsVpnVrfBgpNbrRowStatus_Object = MibTableColumn
mplsVpnVrfBgpNbrRowStatus = _MplsVpnVrfBgpNbrRowStatus_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1, 5),
    _MplsVpnVrfBgpNbrRowStatus_Type()
)
mplsVpnVrfBgpNbrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table.")
_MplsVpnVrfBgpNbrStorageType_Type = StorageType
_MplsVpnVrfBgpNbrStorageType_Object = MibTableColumn
mplsVpnVrfBgpNbrStorageType = _MplsVpnVrfBgpNbrStorageType_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 4, 1, 6),
    _MplsVpnVrfBgpNbrStorageType_Type()
)
mplsVpnVrfBgpNbrStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrStorageType.setDescription("The storage type for this entry.")
_MplsVpnVrfBgpNbrPrefixTable_Object = MibTable
mplsVpnVrfBgpNbrPrefixTable = _MplsVpnVrfBgpNbrPrefixTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5)
)
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrPrefixTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrPrefixTable.setDescription("This table specifies per-VRF vpnv4 multi-protocol prefixes supported by BGP.")
_MplsVpnVrfBgpNbrPrefixEntry_Object = MibTableRow
mplsVpnVrfBgpNbrPrefixEntry = _MplsVpnVrfBgpNbrPrefixEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1)
)
mplsVpnVrfBgpNbrPrefixEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrIpAddrPrefix"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrIpAddrPrefixLen"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrPeer"),
)
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrPrefixEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrPrefixEntry.setDescription("An entry in this table is created by an LSR for every BGP prefix associated with a VRF supporting a MPLS/BGP VPN. The indexing provides an ordering of BGP prefixes per VRF.")
_MplsVpnVrfBgpPathAttrPeer_Type = InetAddress
_MplsVpnVrfBgpPathAttrPeer_Object = MibTableColumn
mplsVpnVrfBgpPathAttrPeer = _MplsVpnVrfBgpPathAttrPeer_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 1),
    _MplsVpnVrfBgpPathAttrPeer_Type()
)
mplsVpnVrfBgpPathAttrPeer.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrPeer.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrPeer.setDescription("The IP address of the peer where the path information was learned.")


class _MplsVpnVrfBgpPathAttrIpAddrPrefixLen_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrIpAddrPrefixLen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_MplsVpnVrfBgpPathAttrIpAddrPrefixLen_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrIpAddrPrefixLen_Object = MibTableColumn
mplsVpnVrfBgpPathAttrIpAddrPrefixLen = _MplsVpnVrfBgpPathAttrIpAddrPrefixLen_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 2),
    _MplsVpnVrfBgpPathAttrIpAddrPrefixLen_Type()
)
mplsVpnVrfBgpPathAttrIpAddrPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrIpAddrPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrIpAddrPrefixLen.setDescription("Length in bits of the IP address prefix in the Network Layer Reachability Information field.")
_MplsVpnVrfBgpPathAttrIpAddrPrefix_Type = InetAddress
_MplsVpnVrfBgpPathAttrIpAddrPrefix_Object = MibTableColumn
mplsVpnVrfBgpPathAttrIpAddrPrefix = _MplsVpnVrfBgpPathAttrIpAddrPrefix_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 3),
    _MplsVpnVrfBgpPathAttrIpAddrPrefix_Type()
)
mplsVpnVrfBgpPathAttrIpAddrPrefix.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrIpAddrPrefix.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrIpAddrPrefix.setDescription("An IP address prefix in the Network Layer Reachability Information field. This object is an IP address containing the prefix with length specified by mplsVpnVrfBgpPathAttrIpAddrPrefixLen. Any bits beyond the length specified by mplsVpnVrfBgpPathAttrIpAddrPrefixLen are zeroed.")


class _MplsVpnVrfBgpPathAttrOrigin_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrOrigin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("igp", 1),
          ("egp", 2),
          ("incomplete", 3))
    )


_MplsVpnVrfBgpPathAttrOrigin_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrOrigin_Object = MibTableColumn
mplsVpnVrfBgpPathAttrOrigin = _MplsVpnVrfBgpPathAttrOrigin_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 4),
    _MplsVpnVrfBgpPathAttrOrigin_Type()
)
mplsVpnVrfBgpPathAttrOrigin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrOrigin.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrOrigin.setDescription("The ultimate origin of the path information.")


class _MplsVpnVrfBgpPathAttrASPathSegment_Type(OctetString):
    """Custom type mplsVpnVrfBgpPathAttrASPathSegment based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 255),
    )


_MplsVpnVrfBgpPathAttrASPathSegment_Type.__name__ = "OctetString"
_MplsVpnVrfBgpPathAttrASPathSegment_Object = MibTableColumn
mplsVpnVrfBgpPathAttrASPathSegment = _MplsVpnVrfBgpPathAttrASPathSegment_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 5),
    _MplsVpnVrfBgpPathAttrASPathSegment_Type()
)
mplsVpnVrfBgpPathAttrASPathSegment.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrASPathSegment.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrASPathSegment.setDescription("The sequence of AS path segments. Each AS path segment is represented by a triple <type, length, value>. The type is a 1-octet field which has two possible values: 1 AS_SET: unordered set of ASs a route in the UPDATE message has traversed 2 AS_SEQUENCE: ordered set of ASs a route in the UPDATE message has traversed. The length is a 1-octet field containing the number of ASs in the value field. The value field contains one or more AS numbers, each AS is represented in the octet string as a pair of octets according to the following algorithm: first-byte-of-pair = ASNumber / 256; second-byte-of-pair = ASNumber & 255;")
_MplsVpnVrfBgpPathAttrNextHop_Type = InetAddress
_MplsVpnVrfBgpPathAttrNextHop_Object = MibTableColumn
mplsVpnVrfBgpPathAttrNextHop = _MplsVpnVrfBgpPathAttrNextHop_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 6),
    _MplsVpnVrfBgpPathAttrNextHop_Type()
)
mplsVpnVrfBgpPathAttrNextHop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrNextHop.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrNextHop.setDescription("The address of the border router that should be used for the destination network.")


class _MplsVpnVrfBgpPathAttrMultiExitDisc_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrMultiExitDisc based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MplsVpnVrfBgpPathAttrMultiExitDisc_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrMultiExitDisc_Object = MibTableColumn
mplsVpnVrfBgpPathAttrMultiExitDisc = _MplsVpnVrfBgpPathAttrMultiExitDisc_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 7),
    _MplsVpnVrfBgpPathAttrMultiExitDisc_Type()
)
mplsVpnVrfBgpPathAttrMultiExitDisc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrMultiExitDisc.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrMultiExitDisc.setDescription("This metric is used to discriminate between multiple exit points to an adjacent autonomous system. A value of -1 indicates the absence of this attribute.")


class _MplsVpnVrfBgpPathAttrLocalPref_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrLocalPref based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MplsVpnVrfBgpPathAttrLocalPref_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrLocalPref_Object = MibTableColumn
mplsVpnVrfBgpPathAttrLocalPref = _MplsVpnVrfBgpPathAttrLocalPref_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 8),
    _MplsVpnVrfBgpPathAttrLocalPref_Type()
)
mplsVpnVrfBgpPathAttrLocalPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrLocalPref.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrLocalPref.setDescription("The originating BGP4 speaker's degree of preference for an advertised route. A value of -1 indicates the absence of this attribute.")


class _MplsVpnVrfBgpPathAttrAtomicAggregate_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrAtomicAggregate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("lessSpecificRrouteNotSelected", 1),
          ("lessSpecificRouteSelected", 2))
    )


_MplsVpnVrfBgpPathAttrAtomicAggregate_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrAtomicAggregate_Object = MibTableColumn
mplsVpnVrfBgpPathAttrAtomicAggregate = _MplsVpnVrfBgpPathAttrAtomicAggregate_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 9),
    _MplsVpnVrfBgpPathAttrAtomicAggregate_Type()
)
mplsVpnVrfBgpPathAttrAtomicAggregate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrAtomicAggregate.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrAtomicAggregate.setDescription("Whether or not the local system has selected a less specific route without selecting a more specific route.")


class _MplsVpnVrfBgpPathAttrAggregatorAS_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrAggregatorAS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsVpnVrfBgpPathAttrAggregatorAS_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrAggregatorAS_Object = MibTableColumn
mplsVpnVrfBgpPathAttrAggregatorAS = _MplsVpnVrfBgpPathAttrAggregatorAS_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 10),
    _MplsVpnVrfBgpPathAttrAggregatorAS_Type()
)
mplsVpnVrfBgpPathAttrAggregatorAS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrAggregatorAS.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrAggregatorAS.setDescription("The AS number of the last BGP4 speaker that performed route aggregation. A value of zero (0) indicates the absence of this attribute.")
_MplsVpnVrfBgpPathAttrAggregatorAddr_Type = InetAddress
_MplsVpnVrfBgpPathAttrAggregatorAddr_Object = MibTableColumn
mplsVpnVrfBgpPathAttrAggregatorAddr = _MplsVpnVrfBgpPathAttrAggregatorAddr_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 11),
    _MplsVpnVrfBgpPathAttrAggregatorAddr_Type()
)
mplsVpnVrfBgpPathAttrAggregatorAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrAggregatorAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrAggregatorAddr.setDescription("The IP address of the last BGP4 speaker that performed route aggregation. A value of 0.0.0.0 indicates the absence of this attribute.")


class _MplsVpnVrfBgpPathAttrCalcLocalPref_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrCalcLocalPref based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_MplsVpnVrfBgpPathAttrCalcLocalPref_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrCalcLocalPref_Object = MibTableColumn
mplsVpnVrfBgpPathAttrCalcLocalPref = _MplsVpnVrfBgpPathAttrCalcLocalPref_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 12),
    _MplsVpnVrfBgpPathAttrCalcLocalPref_Type()
)
mplsVpnVrfBgpPathAttrCalcLocalPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrCalcLocalPref.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrCalcLocalPref.setDescription("The degree of preference calculated by the receiving BGP4 speaker for an advertised route. A value of -1 indicates the absence of this attribute.")


class _MplsVpnVrfBgpPathAttrBest_Type(Integer32):
    """Custom type mplsVpnVrfBgpPathAttrBest based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("false", 1),
          ("true", 2))
    )


_MplsVpnVrfBgpPathAttrBest_Type.__name__ = "Integer32"
_MplsVpnVrfBgpPathAttrBest_Object = MibTableColumn
mplsVpnVrfBgpPathAttrBest = _MplsVpnVrfBgpPathAttrBest_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 13),
    _MplsVpnVrfBgpPathAttrBest_Type()
)
mplsVpnVrfBgpPathAttrBest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrBest.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrBest.setDescription("An indication of whether or not this route was chosen as the best BGP4 route.")


class _MplsVpnVrfBgpPathAttrUnknown_Type(OctetString):
    """Custom type mplsVpnVrfBgpPathAttrUnknown based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_MplsVpnVrfBgpPathAttrUnknown_Type.__name__ = "OctetString"
_MplsVpnVrfBgpPathAttrUnknown_Object = MibTableColumn
mplsVpnVrfBgpPathAttrUnknown = _MplsVpnVrfBgpPathAttrUnknown_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 5, 1, 14),
    _MplsVpnVrfBgpPathAttrUnknown_Type()
)
mplsVpnVrfBgpPathAttrUnknown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrUnknown.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPathAttrUnknown.setDescription("One or more path attributes not understood by this BGP4 speaker. Size zero (0) indicates the absence of such attribute(s). Octets beyond the maximum size, if any, are not recorded by this object.")
_MplsVpnVrfSecTable_Object = MibTable
mplsVpnVrfSecTable = _MplsVpnVrfSecTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 6)
)
if mibBuilder.loadTexts:
    mplsVpnVrfSecTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfSecTable.setDescription("This table specifies per MPLS/BGP VPN VRF Table security features.")
_MplsVpnVrfSecEntry_Object = MibTableRow
mplsVpnVrfSecEntry = _MplsVpnVrfSecEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 6, 1)
)
if mibBuilder.loadTexts:
    mplsVpnVrfSecEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfSecEntry.setDescription("An entry in this table is created by an LSR for every VRF capable of supporting MPLS/BGP VPN. Each entry in this table is used to indicate security-related information for each VRF entry.")
_MplsVpnVrfSecIllegalLabelViolations_Type = Counter32
_MplsVpnVrfSecIllegalLabelViolations_Object = MibTableColumn
mplsVpnVrfSecIllegalLabelViolations = _MplsVpnVrfSecIllegalLabelViolations_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 6, 1, 1),
    _MplsVpnVrfSecIllegalLabelViolations_Type()
)
mplsVpnVrfSecIllegalLabelViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfSecIllegalLabelViolations.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfSecIllegalLabelViolations.setDescription("Indicates the number of illegally received labels on this VPN/VRF.")
_MplsVpnVrfSecIllegalLabelRcvThresh_Type = Unsigned32
_MplsVpnVrfSecIllegalLabelRcvThresh_Object = MibTableColumn
mplsVpnVrfSecIllegalLabelRcvThresh = _MplsVpnVrfSecIllegalLabelRcvThresh_Object(
    (1, 3, 6, 1, 3, 118, 1, 2, 6, 1, 2),
    _MplsVpnVrfSecIllegalLabelRcvThresh_Type()
)
mplsVpnVrfSecIllegalLabelRcvThresh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfSecIllegalLabelRcvThresh.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfSecIllegalLabelRcvThresh.setDescription("The number of illegally received labels above which this notification is issued.")
_MplsVpnPerf_ObjectIdentity = ObjectIdentity
mplsVpnPerf = _MplsVpnPerf_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 1, 3)
)
_MplsVpnVrfPerfTable_Object = MibTable
mplsVpnVrfPerfTable = _MplsVpnVrfPerfTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 3, 1)
)
if mibBuilder.loadTexts:
    mplsVpnVrfPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfTable.setDescription("This table specifies per MPLS/BGP VPN VRF Table performance information.")
_MplsVpnVrfPerfEntry_Object = MibTableRow
mplsVpnVrfPerfEntry = _MplsVpnVrfPerfEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    mplsVpnVrfPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfEntry.setDescription("An entry in this table is created by an LSR for every VRF capable of supporting MPLS/BGP VPN.")
_MplsVpnVrfPerfRoutesAdded_Type = Counter32
_MplsVpnVrfPerfRoutesAdded_Object = MibTableColumn
mplsVpnVrfPerfRoutesAdded = _MplsVpnVrfPerfRoutesAdded_Object(
    (1, 3, 6, 1, 3, 118, 1, 3, 1, 1, 1),
    _MplsVpnVrfPerfRoutesAdded_Type()
)
mplsVpnVrfPerfRoutesAdded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfRoutesAdded.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfRoutesAdded.setDescription("Indicates the number of routes added to this VPN/VRF over the coarse of its lifetime.")
_MplsVpnVrfPerfRoutesDeleted_Type = Counter32
_MplsVpnVrfPerfRoutesDeleted_Object = MibTableColumn
mplsVpnVrfPerfRoutesDeleted = _MplsVpnVrfPerfRoutesDeleted_Object(
    (1, 3, 6, 1, 3, 118, 1, 3, 1, 1, 2),
    _MplsVpnVrfPerfRoutesDeleted_Type()
)
mplsVpnVrfPerfRoutesDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfRoutesDeleted.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfRoutesDeleted.setDescription("Indicates the number of routes removed from this VPN/VRF.")
_MplsVpnVrfPerfCurrNumRoutes_Type = Unsigned32
_MplsVpnVrfPerfCurrNumRoutes_Object = MibTableColumn
mplsVpnVrfPerfCurrNumRoutes = _MplsVpnVrfPerfCurrNumRoutes_Object(
    (1, 3, 6, 1, 3, 118, 1, 3, 1, 1, 3),
    _MplsVpnVrfPerfCurrNumRoutes_Type()
)
mplsVpnVrfPerfCurrNumRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfCurrNumRoutes.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfPerfCurrNumRoutes.setDescription("Indicates the number of routes currently used by this VRF.")
_MplsVpnRoute_ObjectIdentity = ObjectIdentity
mplsVpnRoute = _MplsVpnRoute_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 1, 4)
)
_MplsVpnVrfRouteTable_Object = MibTable
mplsVpnVrfRouteTable = _MplsVpnVrfRouteTable_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1)
)
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTable.setReference("1. RFC 1213 Section 6.6, The IP Group. 2. RFC 2096 ")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTable.setDescription("This table specifies per-interface MPLS/BGP VPN VRF Table routing information. Entries in this table define VRF routing entries associated with the specified MPLS/VPN interfaces. Note that this table contains both BGP and IGP routes, as both may appear in the same VRF.")
_MplsVpnVrfRouteEntry_Object = MibTableRow
mplsVpnVrfRouteEntry = _MplsVpnVrfRouteEntry_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1)
)
mplsVpnVrfRouteEntry.setIndexNames(
    (0, "MPLS-VPN-MIB", "mplsVpnVrfName"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfRouteDest"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfRouteMask"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfRouteTos"),
    (0, "MPLS-VPN-MIB", "mplsVpnVrfRouteNextHop"),
)
if mibBuilder.loadTexts:
    mplsVpnVrfRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteEntry.setDescription("An entry in this table is created by an LSR for every route present configured (either dynamically or statically) within the context of a specific VRF capable of supporting MPLS/BGP VPN. The indexing provides an ordering of VRFs per-VPN interface.")
_MplsVpnVrfRouteDest_Type = InetAddress
_MplsVpnVrfRouteDest_Object = MibTableColumn
mplsVpnVrfRouteDest = _MplsVpnVrfRouteDest_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 1),
    _MplsVpnVrfRouteDest_Type()
)
mplsVpnVrfRouteDest.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteDest.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteDest.setDescription("The destination IP address of this route. This object may not take a Multicast (Class D) address value. Any assignment (implicit or otherwise) of an instance of this object to a value x must be rejected if the bit-wise logical-AND of x with the value of the corresponding instance of the mplsVpnVrfRouteMask object is not equal to x.")
_MplsVpnVrfRouteDestAddrType_Type = InetAddressType
_MplsVpnVrfRouteDestAddrType_Object = MibTableColumn
mplsVpnVrfRouteDestAddrType = _MplsVpnVrfRouteDestAddrType_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 2),
    _MplsVpnVrfRouteDestAddrType_Type()
)
mplsVpnVrfRouteDestAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteDestAddrType.setDescription("The address type of the mplsVpnVrfRouteDest entry.")
_MplsVpnVrfRouteMask_Type = InetAddress
_MplsVpnVrfRouteMask_Object = MibTableColumn
mplsVpnVrfRouteMask = _MplsVpnVrfRouteMask_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 3),
    _MplsVpnVrfRouteMask_Type()
)
mplsVpnVrfRouteMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMask.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMask.setDescription("Indicate the mask to be logical-ANDed with the destination address before being compared to the value in the mplsVpnVrfRouteDest field. For those systems that do not support arbitrary subnet masks, an agent constructs the value of the mplsVpnVrfRouteMask by reference to the IP Address Class. Any assignment (implicit or otherwise) of an instance of this object to a value x must be rejected if the bit-wise logical-AND of x with the value of the corresponding instance of the mplsVpnVrfRouteDest object is not equal to mplsVpnVrfRouteDest.")
_MplsVpnVrfRouteMaskAddrType_Type = InetAddressType
_MplsVpnVrfRouteMaskAddrType_Object = MibTableColumn
mplsVpnVrfRouteMaskAddrType = _MplsVpnVrfRouteMaskAddrType_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 4),
    _MplsVpnVrfRouteMaskAddrType_Type()
)
mplsVpnVrfRouteMaskAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMaskAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMaskAddrType.setDescription("The address type of mplsVpnVrfRouteMask.")
_MplsVpnVrfRouteTos_Type = Unsigned32
_MplsVpnVrfRouteTos_Object = MibTableColumn
mplsVpnVrfRouteTos = _MplsVpnVrfRouteTos_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 5),
    _MplsVpnVrfRouteTos_Type()
)
mplsVpnVrfRouteTos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTos.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTos.setDescription("The IP TOS Field is used to specify the policy to be applied to this route. The encoding of IP TOS is as specified by the following convention. Zero indicates the default path if no more specific policy applies. +-----+-----+-----+-----+-----+-----+-----+-----+ | | | | | PRECEDENCE | TYPE OF SERVICE | 0 | | | | | +-----+-----+-----+-----+-----+-----+-----+-----+ IP TOS IP TOS Field Policy Field Policy Contents Code Contents Code 0 0 0 0 ==> 0 0 0 0 1 ==> 2 0 0 1 0 ==> 4 0 0 1 1 ==> 6 0 1 0 0 ==> 8 0 1 0 1 ==> 10 0 1 1 0 ==> 12 0 1 1 1 ==> 14 1 0 0 0 ==> 16 1 0 0 1 ==> 18 1 0 1 0 ==> 20 1 0 1 1 ==> 22 1 1 0 0 ==> 24 1 1 0 1 ==> 26 1 1 1 0 ==> 28 1 1 1 1 ==> 30.")
_MplsVpnVrfRouteNextHop_Type = InetAddress
_MplsVpnVrfRouteNextHop_Object = MibTableColumn
mplsVpnVrfRouteNextHop = _MplsVpnVrfRouteNextHop_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 6),
    _MplsVpnVrfRouteNextHop_Type()
)
mplsVpnVrfRouteNextHop.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteNextHop.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteNextHop.setDescription("On remote routes, the address of the next system en route; Otherwise, 0.0.0.0. .")
_MplsVpnVrfRouteNextHopAddrType_Type = InetAddressType
_MplsVpnVrfRouteNextHopAddrType_Object = MibTableColumn
mplsVpnVrfRouteNextHopAddrType = _MplsVpnVrfRouteNextHopAddrType_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 7),
    _MplsVpnVrfRouteNextHopAddrType_Type()
)
mplsVpnVrfRouteNextHopAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteNextHopAddrType.setDescription("The address type of the mplsVpnVrfRouteNextHopAddrType object.")
_MplsVpnVrfRouteIfIndex_Type = InterfaceIndex
_MplsVpnVrfRouteIfIndex_Object = MibTableColumn
mplsVpnVrfRouteIfIndex = _MplsVpnVrfRouteIfIndex_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 8),
    _MplsVpnVrfRouteIfIndex_Type()
)
mplsVpnVrfRouteIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteIfIndex.setDescription("The ifIndex value that identifies the local interface through which the next hop of this route should be reached.")


class _MplsVpnVrfRouteType_Type(Integer32):
    """Custom type mplsVpnVrfRouteType based on Integer32"""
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
        *(("other", 1),
          ("reject", 2),
          ("local", 3),
          ("remote", 4))
    )


_MplsVpnVrfRouteType_Type.__name__ = "Integer32"
_MplsVpnVrfRouteType_Object = MibTableColumn
mplsVpnVrfRouteType = _MplsVpnVrfRouteType_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 9),
    _MplsVpnVrfRouteType_Type()
)
mplsVpnVrfRouteType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteType.setDescription("The type of route. Note that local(3) refers to a route for which the next hop is the final destination; remote(4) refers to a route for that the next hop is not the final destination. Routes which do not result in traffic forwarding or rejection should not be displayed even if the implementation keeps them stored internally. reject (2) refers to a route which, if matched, discards the message as unreachable. This is used in some protocols as a means of correctly aggregating routes.")


class _MplsVpnVrfRouteProto_Type(Integer32):
    """Custom type mplsVpnVrfRouteProto based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("local", 2),
          ("netmgmt", 3),
          ("icmp", 4),
          ("egp", 5),
          ("ggp", 6),
          ("hello", 7),
          ("rip", 8),
          ("isIs", 9),
          ("esIs", 10),
          ("ciscoIgrp", 11),
          ("bbnSpfIgp", 12),
          ("ospf", 13),
          ("bgp", 14),
          ("idpr", 15),
          ("ciscoEigrp", 16))
    )


_MplsVpnVrfRouteProto_Type.__name__ = "Integer32"
_MplsVpnVrfRouteProto_Object = MibTableColumn
mplsVpnVrfRouteProto = _MplsVpnVrfRouteProto_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 10),
    _MplsVpnVrfRouteProto_Type()
)
mplsVpnVrfRouteProto.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteProto.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteProto.setDescription("The routing mechanism via which this route was learned. Inclusion of values for gateway rout- ing protocols is not intended to imply that hosts should support those protocols.")
_MplsVpnVrfRouteAge_Type = Unsigned32
_MplsVpnVrfRouteAge_Object = MibTableColumn
mplsVpnVrfRouteAge = _MplsVpnVrfRouteAge_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 11),
    _MplsVpnVrfRouteAge_Type()
)
mplsVpnVrfRouteAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteAge.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteAge.setDescription("The number of seconds since this route was last updated or otherwise determined to be correct. Note that no semantics of `too old' can be implied except through knowledge of the routing protocol by which the route was learned.")
_MplsVpnVrfRouteInfo_Type = ObjectIdentifier
_MplsVpnVrfRouteInfo_Object = MibTableColumn
mplsVpnVrfRouteInfo = _MplsVpnVrfRouteInfo_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 12),
    _MplsVpnVrfRouteInfo_Type()
)
mplsVpnVrfRouteInfo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteInfo.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteInfo.setDescription("A reference to MIB definitions specific to the particular routing protocol which is responsi- ble for this route, as determined by the value specified in the route's mplsVpnVrfRouteProto value. If this information is not present, its value SHOULD be set to the OBJECT IDENTIFIER { 0 0 }, which is a syntactically valid object identif-ier, and any implementation conforming to ASN.1 and the Basic Encoding Rules must be able to generate and recognize this value.")
_MplsVpnVrfRouteNextHopAS_Type = Unsigned32
_MplsVpnVrfRouteNextHopAS_Object = MibTableColumn
mplsVpnVrfRouteNextHopAS = _MplsVpnVrfRouteNextHopAS_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 13),
    _MplsVpnVrfRouteNextHopAS_Type()
)
mplsVpnVrfRouteNextHopAS.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteNextHopAS.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteNextHopAS.setDescription("The Autonomous System Number of the Next Hop. The semantics of this object are determined by the routing-protocol specified in the route's mplsVpnVrfRouteProto value. When this object is unknown or not relevant its value should be set to zero.")
_MplsVpnVrfRouteMetric1_Type = Integer32
_MplsVpnVrfRouteMetric1_Object = MibTableColumn
mplsVpnVrfRouteMetric1 = _MplsVpnVrfRouteMetric1_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 14),
    _MplsVpnVrfRouteMetric1_Type()
)
mplsVpnVrfRouteMetric1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric1.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric1.setDescription("The primary routing metric for this route. The semantics of this metric are determined by the routing-protocol specified in the route's mplsVpnVrfRouteProto value. If this metric is not used, its value should be set to -1.")
_MplsVpnVrfRouteMetric2_Type = Integer32
_MplsVpnVrfRouteMetric2_Object = MibTableColumn
mplsVpnVrfRouteMetric2 = _MplsVpnVrfRouteMetric2_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 15),
    _MplsVpnVrfRouteMetric2_Type()
)
mplsVpnVrfRouteMetric2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric2.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric2.setDescription("An alternate routing metric for this route. The semantics of this metric are determined by the routing-protocol specified in the route's mplsVpnVrfRouteProto value. If this metric is not used, its value should be set to -1.")
_MplsVpnVrfRouteMetric3_Type = Integer32
_MplsVpnVrfRouteMetric3_Object = MibTableColumn
mplsVpnVrfRouteMetric3 = _MplsVpnVrfRouteMetric3_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 16),
    _MplsVpnVrfRouteMetric3_Type()
)
mplsVpnVrfRouteMetric3.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric3.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric3.setDescription("An alternate routing metric for this route. The semantics of this metric are determined by the routing-protocol specified in the route's mplsVpnVrfRouteProto value. If this metric is not used, its value should be set to -1.")
_MplsVpnVrfRouteMetric4_Type = Integer32
_MplsVpnVrfRouteMetric4_Object = MibTableColumn
mplsVpnVrfRouteMetric4 = _MplsVpnVrfRouteMetric4_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 17),
    _MplsVpnVrfRouteMetric4_Type()
)
mplsVpnVrfRouteMetric4.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric4.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric4.setDescription("An alternate routing metric for this route. The semantics of this metric are determined by the routing-protocol specified in the route's mplsVpnVrfRouteProto value. If this metric is not used, its value should be set to -1.")
_MplsVpnVrfRouteMetric5_Type = Integer32
_MplsVpnVrfRouteMetric5_Object = MibTableColumn
mplsVpnVrfRouteMetric5 = _MplsVpnVrfRouteMetric5_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 18),
    _MplsVpnVrfRouteMetric5_Type()
)
mplsVpnVrfRouteMetric5.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric5.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteMetric5.setDescription("An alternate routing metric for this route. The semantics of this metric are determined by the routing-protocol specified in the route's mplsVpnVrfRouteProto value. If this metric is not used, its value should be set to -1.")
_MplsVpnVrfRouteRowStatus_Type = RowStatus
_MplsVpnVrfRouteRowStatus_Object = MibTableColumn
mplsVpnVrfRouteRowStatus = _MplsVpnVrfRouteRowStatus_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 19),
    _MplsVpnVrfRouteRowStatus_Type()
)
mplsVpnVrfRouteRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteRowStatus.setDescription("Row status for this table. It is used according to row installation and removal conventions.")
_MplsVpnVrfRouteStorageType_Type = StorageType
_MplsVpnVrfRouteStorageType_Object = MibTableColumn
mplsVpnVrfRouteStorageType = _MplsVpnVrfRouteStorageType_Object(
    (1, 3, 6, 1, 3, 118, 1, 4, 1, 1, 20),
    _MplsVpnVrfRouteStorageType_Type()
)
mplsVpnVrfRouteStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteStorageType.setDescription("Storage type value.")
_MplsVpnConformance_ObjectIdentity = ObjectIdentity
mplsVpnConformance = _MplsVpnConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 3)
)
_MplsVpnGroups_ObjectIdentity = ObjectIdentity
mplsVpnGroups = _MplsVpnGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 3, 1)
)
_MplsVpnCompliances_ObjectIdentity = ObjectIdentity
mplsVpnCompliances = _MplsVpnCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 118, 3, 2)
)
mplsVpnVrfEntry.registerAugmentions(
    ("MPLS-VPN-MIB",
     "mplsVpnVrfSecEntry")
)
mplsVpnVrfSecEntry.setIndexNames(*mplsVpnVrfEntry.getIndexNames())
mplsVpnVrfEntry.registerAugmentions(
    ("MPLS-VPN-MIB",
     "mplsVpnVrfPerfEntry")
)
mplsVpnVrfPerfEntry.setIndexNames(*mplsVpnVrfEntry.getIndexNames())

# Managed Objects groups

mplsVpnScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 1)
)
mplsVpnScalarGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnConfiguredVrfs"),
        ("MPLS-VPN-MIB", "mplsVpnActiveVrfs"),
        ("MPLS-VPN-MIB", "mplsVpnConnectedInterfaces"),
        ("MPLS-VPN-MIB", "mplsVpnNotificationEnable"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfMaxPossibleRoutes"))
)
if mibBuilder.loadTexts:
    mplsVpnScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnScalarGroup.setDescription("Collection of scalar objects required for MPLS VPN management.")

mplsVpnVrfGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 2)
)
mplsVpnVrfGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfDescription"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteDistinguisher"),
        ("MPLS-VPN-MIB", "mplsVpnVrfCreationTime"),
        ("MPLS-VPN-MIB", "mplsVpnVrfOperStatus"),
        ("MPLS-VPN-MIB", "mplsVpnVrfActiveInterfaces"),
        ("MPLS-VPN-MIB", "mplsVpnVrfAssociatedInterfaces"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfMidRouteThreshold"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfHighRouteThreshold"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfMaxRoutes"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfLastChanged"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfRowStatus"),
        ("MPLS-VPN-MIB", "mplsVpnVrfConfStorageType"))
)
if mibBuilder.loadTexts:
    mplsVpnVrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfGroup.setDescription("Collection of objects needed for MPLS VPN VRF management.")

mplsVpnInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 3)
)
mplsVpnInterfaceGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnInterfaceLabelEdgeType"),
        ("MPLS-VPN-MIB", "mplsVpnInterfaceVpnClassification"),
        ("MPLS-VPN-MIB", "mplsVpnInterfaceVpnRouteDistProtocol"),
        ("MPLS-VPN-MIB", "mplsVpnInterfaceConfStorageType"),
        ("MPLS-VPN-MIB", "mplsVpnInterfaceConfRowStatus"))
)
if mibBuilder.loadTexts:
    mplsVpnInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnInterfaceGroup.setDescription("Collection of objects needed for MPLS VPN interface management.")

mplsVpnPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 4)
)
mplsVpnPerfGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfPerfRoutesAdded"),
        ("MPLS-VPN-MIB", "mplsVpnVrfPerfRoutesDeleted"),
        ("MPLS-VPN-MIB", "mplsVpnVrfPerfCurrNumRoutes"))
)
if mibBuilder.loadTexts:
    mplsVpnPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnPerfGroup.setDescription("Collection of objects needed for MPLS VPN performance information.")

mplsVpnVrfBgpNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 5)
)
mplsVpnVrfBgpNbrGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfBgpNbrRole"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpNbrType"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpNbrAddr"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpNbrRowStatus"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpNbrStorageType"))
)
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpNbrGroup.setDescription("Collection of objects needed for MPLS VPN bgp neighbor-related information.")

mplsVpnVrfBgpPrefixGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 6)
)
mplsVpnVrfBgpPrefixGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrOrigin"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrASPathSegment"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrNextHop"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrMultiExitDisc"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrLocalPref"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrAtomicAggregate"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrAggregatorAS"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrAggregatorAddr"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrCalcLocalPref"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrBest"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpPathAttrUnknown"))
)
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPrefixGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfBgpPrefixGroup.setDescription("Collection of objects needed for MPLS VPN bgp neighbor-related information.")

mplsVpnSecGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 7)
)
mplsVpnSecGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfSecIllegalLabelViolations"),
        ("MPLS-VPN-MIB", "mplsVpnVrfSecIllegalLabelRcvThresh"))
)
if mibBuilder.loadTexts:
    mplsVpnSecGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnSecGroup.setDescription("Collection of objects needed for MPLS VPN security-related information.")

mplsVpnVrfRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 8)
)
mplsVpnVrfRouteGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfRouteDestAddrType"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteMaskAddrType"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteNextHopAddrType"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteIfIndex"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteType"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteProto"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteAge"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteInfo"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteNextHopAS"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteMetric1"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteMetric2"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteMetric3"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteMetric4"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteMetric5"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteRowStatus"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteStorageType"))
)
if mibBuilder.loadTexts:
    mplsVpnVrfRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteGroup.setDescription("Objects required for VRF route table management.")

mplsVpnVrfRouteTargetGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 9)
)
mplsVpnVrfRouteTargetGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnVrfRouteTarget"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteTargetDescr"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteTargetRowStatus"))
)
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsVpnVrfRouteTargetGroup.setDescription("Objects required for VRF route target management.")


# Notification objects

mplsVrfIfUp = NotificationType(
    (1, 3, 6, 1, 3, 118, 0, 1)
)
if mibBuilder.loadTexts:
    mplsVrfIfUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsVrfIfUp.setDescription("This notification is generated when: a. The ifOperStatus of an interface associated with a VRF changes to the up(1) state. b. When an interface with ifOperStatus = up(1) is associated with a VRF.")

mplsVrfIfDown = NotificationType(
    (1, 3, 6, 1, 3, 118, 0, 2)
)
if mibBuilder.loadTexts:
    mplsVrfIfDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsVrfIfDown.setDescription("This notification is generated when: a. The ifOperStatus of an interface associated with a VRF changes to the down(1) state. b. When an interface with ifOperStatus = up(1) state is disassociated with a VRF.")

mplsNumVrfRouteMidThreshExceeded = NotificationType(
    (1, 3, 6, 1, 3, 118, 0, 3)
)
if mibBuilder.loadTexts:
    mplsNumVrfRouteMidThreshExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsNumVrfRouteMidThreshExceeded.setDescription("This notification is generated when the number of routes contained by the specified VRF exceeds the value indicated by mplsVrfMidRouteThreshold.")

mplsNumVrfRouteMaxThreshExceeded = NotificationType(
    (1, 3, 6, 1, 3, 118, 0, 4)
)
if mibBuilder.loadTexts:
    mplsNumVrfRouteMaxThreshExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsNumVrfRouteMaxThreshExceeded.setDescription("This notification is generated when the number of routes contained by the specified VRF reaches or attempts to exceed the maximum allowed value as indicated by mplsVrfMaxRouteThreshold.")

mplsNumVrfSecIllegalLabelThreshExceeded = NotificationType(
    (1, 3, 6, 1, 3, 118, 0, 5)
)
if mibBuilder.loadTexts:
    mplsNumVrfSecIllegalLabelThreshExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsNumVrfSecIllegalLabelThreshExceeded.setDescription("This notification is generated when the number of illegal label violations on a VRF as indicated by mplsVpnVrfSecIllegalLabelViolations has exceeded mplsVpnVrfSecIllegalLabelRcvThresh. The threshold is not included in the varbind here because the value of mplsVpnVrfSecIllegalLabelViolations should be one greater than the threshold at the time this notification is issued.")


# Notifications groups

mplsVpnNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 3, 118, 3, 1, 10)
)
mplsVpnNotificationGroup.setObjects(
      *(("MPLS-VPN-MIB", "mplsVrfIfUp"),
        ("MPLS-VPN-MIB", "mplsVrfIfDown"),
        ("MPLS-VPN-MIB", "mplsNumVrfRouteMidThreshExceeded"),
        ("MPLS-VPN-MIB", "mplsNumVrfRouteMaxThreshExceeded"),
        ("MPLS-VPN-MIB", "mplsNumVrfSecIllegalLabelThreshExceeded"))
)
if mibBuilder.loadTexts:
    mplsVpnNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsVpnNotificationGroup.setDescription("Objects required for MPLS VPN notifications.")


# Agent capabilities


# Module compliance

mplsVpnModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 118, 3, 2, 1)
)
mplsVpnModuleCompliance.setObjects(
      *(("MPLS-VPN-MIB", "mplsVpnScalarGroup"),
        ("MPLS-VPN-MIB", "mplsVpnVrfGroup"),
        ("MPLS-VPN-MIB", "mplsVpnInterfaceGroup"),
        ("MPLS-VPN-MIB", "mplsVpnPerfGroup"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteGroup"),
        ("MPLS-VPN-MIB", "mplsVpnVrfBgpNbrGroup"),
        ("MPLS-VPN-MIB", "mplsVpnVrfRouteTargetGroup"))
)
if mibBuilder.loadTexts:
    mplsVpnModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsVpnModuleCompliance.setDescription("Compliance statement for agents that support the MPLS VPN MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-VPN-MIB",
    **{"MplsVpnId": MplsVpnId,
       "MplsVpnRouteDistinguisher": MplsVpnRouteDistinguisher,
       "mplsVpnMIB": mplsVpnMIB,
       "mplsVpnNotifications": mplsVpnNotifications,
       "mplsVrfIfUp": mplsVrfIfUp,
       "mplsVrfIfDown": mplsVrfIfDown,
       "mplsNumVrfRouteMidThreshExceeded": mplsNumVrfRouteMidThreshExceeded,
       "mplsNumVrfRouteMaxThreshExceeded": mplsNumVrfRouteMaxThreshExceeded,
       "mplsNumVrfSecIllegalLabelThreshExceeded": mplsNumVrfSecIllegalLabelThreshExceeded,
       "mplsVpnObjects": mplsVpnObjects,
       "mplsVpnScalars": mplsVpnScalars,
       "mplsVpnConfiguredVrfs": mplsVpnConfiguredVrfs,
       "mplsVpnActiveVrfs": mplsVpnActiveVrfs,
       "mplsVpnConnectedInterfaces": mplsVpnConnectedInterfaces,
       "mplsVpnNotificationEnable": mplsVpnNotificationEnable,
       "mplsVpnVrfConfMaxPossibleRoutes": mplsVpnVrfConfMaxPossibleRoutes,
       "mplsVpnConf": mplsVpnConf,
       "mplsVpnInterfaceConfTable": mplsVpnInterfaceConfTable,
       "mplsVpnInterfaceConfEntry": mplsVpnInterfaceConfEntry,
       "mplsVpnInterfaceConfIndex": mplsVpnInterfaceConfIndex,
       "mplsVpnInterfaceLabelEdgeType": mplsVpnInterfaceLabelEdgeType,
       "mplsVpnInterfaceVpnClassification": mplsVpnInterfaceVpnClassification,
       "mplsVpnInterfaceVpnRouteDistProtocol": mplsVpnInterfaceVpnRouteDistProtocol,
       "mplsVpnInterfaceConfStorageType": mplsVpnInterfaceConfStorageType,
       "mplsVpnInterfaceConfRowStatus": mplsVpnInterfaceConfRowStatus,
       "mplsVpnVrfTable": mplsVpnVrfTable,
       "mplsVpnVrfEntry": mplsVpnVrfEntry,
       "mplsVpnVrfName": mplsVpnVrfName,
       "mplsVpnVrfDescription": mplsVpnVrfDescription,
       "mplsVpnVrfRouteDistinguisher": mplsVpnVrfRouteDistinguisher,
       "mplsVpnVrfCreationTime": mplsVpnVrfCreationTime,
       "mplsVpnVrfOperStatus": mplsVpnVrfOperStatus,
       "mplsVpnVrfActiveInterfaces": mplsVpnVrfActiveInterfaces,
       "mplsVpnVrfAssociatedInterfaces": mplsVpnVrfAssociatedInterfaces,
       "mplsVpnVrfConfMidRouteThreshold": mplsVpnVrfConfMidRouteThreshold,
       "mplsVpnVrfConfHighRouteThreshold": mplsVpnVrfConfHighRouteThreshold,
       "mplsVpnVrfConfMaxRoutes": mplsVpnVrfConfMaxRoutes,
       "mplsVpnVrfConfLastChanged": mplsVpnVrfConfLastChanged,
       "mplsVpnVrfConfRowStatus": mplsVpnVrfConfRowStatus,
       "mplsVpnVrfConfStorageType": mplsVpnVrfConfStorageType,
       "mplsVpnVrfRouteTargetTable": mplsVpnVrfRouteTargetTable,
       "mplsVpnVrfRouteTargetEntry": mplsVpnVrfRouteTargetEntry,
       "mplsVpnVrfRouteTargetIndex": mplsVpnVrfRouteTargetIndex,
       "mplsVpnVrfRouteTargetType": mplsVpnVrfRouteTargetType,
       "mplsVpnVrfRouteTarget": mplsVpnVrfRouteTarget,
       "mplsVpnVrfRouteTargetDescr": mplsVpnVrfRouteTargetDescr,
       "mplsVpnVrfRouteTargetRowStatus": mplsVpnVrfRouteTargetRowStatus,
       "mplsVpnVrfBgpNbrAddrTable": mplsVpnVrfBgpNbrAddrTable,
       "mplsVpnVrfBgpNbrAddrEntry": mplsVpnVrfBgpNbrAddrEntry,
       "mplsVpnVrfBgpNbrIndex": mplsVpnVrfBgpNbrIndex,
       "mplsVpnVrfBgpNbrRole": mplsVpnVrfBgpNbrRole,
       "mplsVpnVrfBgpNbrType": mplsVpnVrfBgpNbrType,
       "mplsVpnVrfBgpNbrAddr": mplsVpnVrfBgpNbrAddr,
       "mplsVpnVrfBgpNbrRowStatus": mplsVpnVrfBgpNbrRowStatus,
       "mplsVpnVrfBgpNbrStorageType": mplsVpnVrfBgpNbrStorageType,
       "mplsVpnVrfBgpNbrPrefixTable": mplsVpnVrfBgpNbrPrefixTable,
       "mplsVpnVrfBgpNbrPrefixEntry": mplsVpnVrfBgpNbrPrefixEntry,
       "mplsVpnVrfBgpPathAttrPeer": mplsVpnVrfBgpPathAttrPeer,
       "mplsVpnVrfBgpPathAttrIpAddrPrefixLen": mplsVpnVrfBgpPathAttrIpAddrPrefixLen,
       "mplsVpnVrfBgpPathAttrIpAddrPrefix": mplsVpnVrfBgpPathAttrIpAddrPrefix,
       "mplsVpnVrfBgpPathAttrOrigin": mplsVpnVrfBgpPathAttrOrigin,
       "mplsVpnVrfBgpPathAttrASPathSegment": mplsVpnVrfBgpPathAttrASPathSegment,
       "mplsVpnVrfBgpPathAttrNextHop": mplsVpnVrfBgpPathAttrNextHop,
       "mplsVpnVrfBgpPathAttrMultiExitDisc": mplsVpnVrfBgpPathAttrMultiExitDisc,
       "mplsVpnVrfBgpPathAttrLocalPref": mplsVpnVrfBgpPathAttrLocalPref,
       "mplsVpnVrfBgpPathAttrAtomicAggregate": mplsVpnVrfBgpPathAttrAtomicAggregate,
       "mplsVpnVrfBgpPathAttrAggregatorAS": mplsVpnVrfBgpPathAttrAggregatorAS,
       "mplsVpnVrfBgpPathAttrAggregatorAddr": mplsVpnVrfBgpPathAttrAggregatorAddr,
       "mplsVpnVrfBgpPathAttrCalcLocalPref": mplsVpnVrfBgpPathAttrCalcLocalPref,
       "mplsVpnVrfBgpPathAttrBest": mplsVpnVrfBgpPathAttrBest,
       "mplsVpnVrfBgpPathAttrUnknown": mplsVpnVrfBgpPathAttrUnknown,
       "mplsVpnVrfSecTable": mplsVpnVrfSecTable,
       "mplsVpnVrfSecEntry": mplsVpnVrfSecEntry,
       "mplsVpnVrfSecIllegalLabelViolations": mplsVpnVrfSecIllegalLabelViolations,
       "mplsVpnVrfSecIllegalLabelRcvThresh": mplsVpnVrfSecIllegalLabelRcvThresh,
       "mplsVpnPerf": mplsVpnPerf,
       "mplsVpnVrfPerfTable": mplsVpnVrfPerfTable,
       "mplsVpnVrfPerfEntry": mplsVpnVrfPerfEntry,
       "mplsVpnVrfPerfRoutesAdded": mplsVpnVrfPerfRoutesAdded,
       "mplsVpnVrfPerfRoutesDeleted": mplsVpnVrfPerfRoutesDeleted,
       "mplsVpnVrfPerfCurrNumRoutes": mplsVpnVrfPerfCurrNumRoutes,
       "mplsVpnRoute": mplsVpnRoute,
       "mplsVpnVrfRouteTable": mplsVpnVrfRouteTable,
       "mplsVpnVrfRouteEntry": mplsVpnVrfRouteEntry,
       "mplsVpnVrfRouteDest": mplsVpnVrfRouteDest,
       "mplsVpnVrfRouteDestAddrType": mplsVpnVrfRouteDestAddrType,
       "mplsVpnVrfRouteMask": mplsVpnVrfRouteMask,
       "mplsVpnVrfRouteMaskAddrType": mplsVpnVrfRouteMaskAddrType,
       "mplsVpnVrfRouteTos": mplsVpnVrfRouteTos,
       "mplsVpnVrfRouteNextHop": mplsVpnVrfRouteNextHop,
       "mplsVpnVrfRouteNextHopAddrType": mplsVpnVrfRouteNextHopAddrType,
       "mplsVpnVrfRouteIfIndex": mplsVpnVrfRouteIfIndex,
       "mplsVpnVrfRouteType": mplsVpnVrfRouteType,
       "mplsVpnVrfRouteProto": mplsVpnVrfRouteProto,
       "mplsVpnVrfRouteAge": mplsVpnVrfRouteAge,
       "mplsVpnVrfRouteInfo": mplsVpnVrfRouteInfo,
       "mplsVpnVrfRouteNextHopAS": mplsVpnVrfRouteNextHopAS,
       "mplsVpnVrfRouteMetric1": mplsVpnVrfRouteMetric1,
       "mplsVpnVrfRouteMetric2": mplsVpnVrfRouteMetric2,
       "mplsVpnVrfRouteMetric3": mplsVpnVrfRouteMetric3,
       "mplsVpnVrfRouteMetric4": mplsVpnVrfRouteMetric4,
       "mplsVpnVrfRouteMetric5": mplsVpnVrfRouteMetric5,
       "mplsVpnVrfRouteRowStatus": mplsVpnVrfRouteRowStatus,
       "mplsVpnVrfRouteStorageType": mplsVpnVrfRouteStorageType,
       "mplsVpnConformance": mplsVpnConformance,
       "mplsVpnGroups": mplsVpnGroups,
       "mplsVpnScalarGroup": mplsVpnScalarGroup,
       "mplsVpnVrfGroup": mplsVpnVrfGroup,
       "mplsVpnInterfaceGroup": mplsVpnInterfaceGroup,
       "mplsVpnPerfGroup": mplsVpnPerfGroup,
       "mplsVpnVrfBgpNbrGroup": mplsVpnVrfBgpNbrGroup,
       "mplsVpnVrfBgpPrefixGroup": mplsVpnVrfBgpPrefixGroup,
       "mplsVpnSecGroup": mplsVpnSecGroup,
       "mplsVpnVrfRouteGroup": mplsVpnVrfRouteGroup,
       "mplsVpnVrfRouteTargetGroup": mplsVpnVrfRouteTargetGroup,
       "mplsVpnNotificationGroup": mplsVpnNotificationGroup,
       "mplsVpnCompliances": mplsVpnCompliances,
       "mplsVpnModuleCompliance": mplsVpnModuleCompliance}
)

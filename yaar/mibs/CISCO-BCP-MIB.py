# SNMP MIB module (CISCO-BCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:00 2026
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

ciscoBcpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 275)
)
if mibBuilder.loadTexts:
    ciscoBcpMIB.setRevisions(
        ("2004-08-31 00:00",
         "2002-08-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBcpMIB.setLastUpdated("200408310000Z")
if mibBuilder.loadTexts:
    ciscoBcpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBcpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: osm-wan-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBcpMIB.setDescription("This MIB module describes the Managed Objects for of Bridge Control Protocol (RFC2878). This MIB is influenced by RFC1474. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoBcpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBcpMIBObjects = _CiscoBcpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1)
)
_BcpOperTable_Object = MibTable
bcpOperTable = _BcpOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 1)
)
if mibBuilder.loadTexts:
    bcpOperTable.setStatus("current")
if mibBuilder.loadTexts:
    bcpOperTable.setDescription("Table containing the status of the local BCP entity that is related to the operation of Bridging Control Protocol.")
_BcpOperEntry_Object = MibTableRow
bcpOperEntry = _BcpOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 1, 1)
)
bcpOperEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    bcpOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    bcpOperEntry.setDescription("Operational status information for a particular BCP link. For all entries in ifTable with ifType ppp(23), there will be an entry in this table.")


class _BcpOperStatus_Type(Integer32):
    """Custom type bcpOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("open", 1),
          ("closed", 2),
          ("listening", 3))
    )


_BcpOperStatus_Type.__name__ = "Integer32"
_BcpOperStatus_Object = MibTableColumn
bcpOperStatus = _BcpOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 1, 1, 1),
    _BcpOperStatus_Type()
)
bcpOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bcpOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    bcpOperStatus.setDescription("The operational status of the Bridge Control Protocol. The possible values are : open(1) - the BCP link is up and both ends are configured in the compatible manner. closed(2) - the BCP link is down and neither ends are configured. listening(3) - the local BCP entity is configured and the remote end is not configured compatibly.")
_BcpConfigTable_Object = MibTable
bcpConfigTable = _BcpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2)
)
if mibBuilder.loadTexts:
    bcpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigTable.setDescription("Table containing the configuration information for the local BCP entity that is related to the operation of Bridging over the PPP link.")
_BcpConfigEntry_Object = MibTableRow
bcpConfigEntry = _BcpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1)
)
bcpConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    bcpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigEntry.setDescription("Bridging Configuration information for a particular BCP link. For all entries in ifTable with ifType ppp(23), there will be an entry in this table.")


class _BcpConfigBridgeIdControl_Type(Integer32):
    """Custom type bcpConfigBridgeIdControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigBridgeIdControl_Type.__name__ = "Integer32"
_BcpConfigBridgeIdControl_Object = MibTableColumn
bcpConfigBridgeIdControl = _BcpConfigBridgeIdControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 1),
    _BcpConfigBridgeIdControl_Type()
)
bcpConfigBridgeIdControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigBridgeIdControl.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigBridgeIdControl.setReference("Section 5.1, Bridge-Identification, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigBridgeIdControl.setDescription("The Bridge-Identification configuration option is designed for use when the line is an interface between half bridges connecting virtual or physical LAN segments. When enabled the local BCP entity initiates a Bridge Identification Option negotiation. ")


class _BcpConfigBridgeId_Type(Unsigned32):
    """Custom type bcpConfigBridgeId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_BcpConfigBridgeId_Type.__name__ = "Unsigned32"
_BcpConfigBridgeId_Object = MibTableColumn
bcpConfigBridgeId = _BcpConfigBridgeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 2),
    _BcpConfigBridgeId_Type()
)
bcpConfigBridgeId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigBridgeId.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigBridgeId.setReference("Section 5.1, Bridge-Identification, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigBridgeId.setDescription("The bridge number of the local BCP entity. This value is meaningful only when the local BCP entity has negotiated the BridgeId Configuration option, which means the value of bcpConfigBridgeIdControl is enabled(1). The two half bridges must agree on the bridge number.")


class _BcpConfigLineIdControl_Type(Integer32):
    """Custom type bcpConfigLineIdControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigLineIdControl_Type.__name__ = "Integer32"
_BcpConfigLineIdControl_Object = MibTableColumn
bcpConfigLineIdControl = _BcpConfigLineIdControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 3),
    _BcpConfigLineIdControl_Type()
)
bcpConfigLineIdControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigLineIdControl.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigLineIdControl.setReference("Section 5.2 , Line Identification, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigLineIdControl.setDescription("The Line-Identification configuration option is designed for use when the line is assigned a LAN segment number. When enabled the local BCP entity initiates a Line Identification Option negotiation.")


class _BcpConfigLineId_Type(Unsigned32):
    """Custom type bcpConfigLineId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_BcpConfigLineId_Type.__name__ = "Unsigned32"
_BcpConfigLineId_Object = MibTableColumn
bcpConfigLineId = _BcpConfigLineId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 4),
    _BcpConfigLineId_Type()
)
bcpConfigLineId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigLineId.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigLineId.setReference("Section 5.2, Line-Identification, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigLineId.setDescription("The LAN segment number of the local BCP entity. This value is meaningful only when the local BCP entity negotiated the LineId Configuration option, which means the value of bcpConfigLineIdControl is enabled(1). The two half bridges must agree on the LAN segment number.")


class _BcpConfigMacSupport_Type(Integer32):
    """Custom type bcpConfigMacSupport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigMacSupport_Type.__name__ = "Integer32"
_BcpConfigMacSupport_Object = MibTableColumn
bcpConfigMacSupport = _BcpConfigMacSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 5),
    _BcpConfigMacSupport_Type()
)
bcpConfigMacSupport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigMacSupport.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigMacSupport.setReference("Section 5.3 , MAC-Support, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigMacSupport.setDescription("The Mac-Support configuration option is provided to permit implementations to indicate the sort of traffic they are prepared to receive. When enabled the local BCP entity initiates a Mac-Support Option negotiation. ")


class _BcpConfigMacType_Type(Integer32):
    """Custom type bcpConfigMacType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              11,
              12)
        )
    )
    namedValues = NamedValues(
        *(("ieee802dot3Canonical", 1),
          ("ieee802dot4Canonical", 2),
          ("ieee802dot5NonCanonical", 3),
          ("fddiNonCanonical", 4),
          ("ieee802dot5Canonical", 11),
          ("fddiCanonical", 12))
    )


_BcpConfigMacType_Type.__name__ = "Integer32"
_BcpConfigMacType_Object = MibTableColumn
bcpConfigMacType = _BcpConfigMacType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 6),
    _BcpConfigMacType_Type()
)
bcpConfigMacType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigMacType.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigMacType.setReference("Section 5.3, Mac-Support, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigMacType.setDescription("The MAC type that this local BCP entity is prepared to receive and service. This value is meaningful only when the local BCP entity has negotiated the MAC-Support Configuration option, which means the value of bcpConfigMacSupport is enabled(1). These values definition are specified in the most recent RFC1700. ")


class _BcpConfigTinygram_Type(Integer32):
    """Custom type bcpConfigTinygram based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigTinygram_Type.__name__ = "Integer32"
_BcpConfigTinygram_Object = MibTableColumn
bcpConfigTinygram = _BcpConfigTinygram_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 7),
    _BcpConfigTinygram_Type()
)
bcpConfigTinygram.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigTinygram.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigTinygram.setReference("Section 5.4 , Tinygram-Compression, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigTinygram.setDescription("The Tinygram-Compression configuration option permits implementations to indicate support for Tinygram Compression. When enabled the local BCP Entity initiates a Tinygram-Compression Option negotiation. ")


class _BcpConfigMacAddressControl_Type(Integer32):
    """Custom type bcpConfigMacAddressControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigMacAddressControl_Type.__name__ = "Integer32"
_BcpConfigMacAddressControl_Object = MibTableColumn
bcpConfigMacAddressControl = _BcpConfigMacAddressControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 8),
    _BcpConfigMacAddressControl_Type()
)
bcpConfigMacAddressControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigMacAddressControl.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigMacAddressControl.setReference("Section 5.5 , Mac-Address , of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigMacAddressControl.setDescription("The Mac-Address configuration option enables the implementations to announce its MAC address or have one assigned. When enabled the local BCP Entity initiates a Mac-Address Option negotiation. ")


class _BcpConfigMacAddress_Type(DisplayString):
    """Custom type bcpConfigMacAddress based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_BcpConfigMacAddress_Type.__name__ = "DisplayString"
_BcpConfigMacAddress_Object = MibTableColumn
bcpConfigMacAddress = _BcpConfigMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 9),
    _BcpConfigMacAddress_Type()
)
bcpConfigMacAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigMacAddress.setReference("Section 5.5, MAC-Address, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigMacAddress.setDescription("This value is meaningful only when the local BCP entity has negotiated the MAC-Address configuration option, which means the value of bcpConfigMacAddressControl is enabled(1). If it is non-zero format, the local BCP get its MAC address announced. It is represented in IEEE 802.1 Canonical format. If it is in zero format, i.e. 00-00-00-00-00-00 then the implementation of the system wishes to have a MAC address assigned.")


class _BcpConfigSpanTreeControl_Type(Integer32):
    """Custom type bcpConfigSpanTreeControl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigSpanTreeControl_Type.__name__ = "Integer32"
_BcpConfigSpanTreeControl_Object = MibTableColumn
bcpConfigSpanTreeControl = _BcpConfigSpanTreeControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 10),
    _BcpConfigSpanTreeControl_Type()
)
bcpConfigSpanTreeControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigSpanTreeControl.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigSpanTreeControl.setReference("Section 5.6, Spanning-Tree-Protocol, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigSpanTreeControl.setDescription("The Spanning-Tree-Protocol configuration option enables a bridge to remain compatible with older implementations of BCP. When enabled the local BCP Entity initiates a Spanning-Tree-Protocol Option negotiation. ")


class _BcpConfigSpanTree_Type(Integer32):
    """Custom type bcpConfigSpanTree based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("null", 0),
          ("ieee802dot1D", 1),
          ("ieee802dot1GExtended", 2),
          ("ibmSourceRoute", 3),
          ("decLanBridge100", 4))
    )


_BcpConfigSpanTree_Type.__name__ = "Integer32"
_BcpConfigSpanTree_Object = MibTableColumn
bcpConfigSpanTree = _BcpConfigSpanTree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 11),
    _BcpConfigSpanTree_Type()
)
bcpConfigSpanTree.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigSpanTree.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigSpanTree.setReference("Section 5.6, Spanning-Tree-Protocol, of RFC 2878")
if mibBuilder.loadTexts:
    bcpConfigSpanTree.setDescription("The desired spanning tree protocol of the local BCP entity. The listing values of the Spanning- Tree Protocol are specified in the most recent RFC1700. This value is meaningful only when the local BCP entity has negotiated the Spanning-Tree-Protocol configuration option, which means the value of bcpConfigSpanTreeControl is enabled(1). ")


class _BcpConfigIeee802dot1qTagged_Type(Integer32):
    """Custom type bcpConfigIeee802dot1qTagged based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigIeee802dot1qTagged_Type.__name__ = "Integer32"
_BcpConfigIeee802dot1qTagged_Object = MibTableColumn
bcpConfigIeee802dot1qTagged = _BcpConfigIeee802dot1qTagged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 12),
    _BcpConfigIeee802dot1qTagged_Type()
)
bcpConfigIeee802dot1qTagged.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigIeee802dot1qTagged.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigIeee802dot1qTagged.setReference("Section 5.7, IEEE-802-Tagged-Frame, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigIeee802dot1qTagged.setDescription("The IEEE-802-Tagged-Frame configuration option permits the implementation to support for IEEE 802.1q Tagged Frame. When enabled the local BCP Entity initiates a IEEE-802-Tagged-Frame Option negotiation. ")


class _BcpConfigMgmtInline_Type(Integer32):
    """Custom type bcpConfigMgmtInline based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigMgmtInline_Type.__name__ = "Integer32"
_BcpConfigMgmtInline_Object = MibTableColumn
bcpConfigMgmtInline = _BcpConfigMgmtInline_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 13),
    _BcpConfigMgmtInline_Type()
)
bcpConfigMgmtInline.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigMgmtInline.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigMgmtInline.setReference("Section 5.8 , Management-Inline, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigMgmtInline.setDescription("The Management-Inline configuration option indicates that the system is willing to receive any IEEE-defined inter-bridge protocols. When enabled if the local BCP Entity initiates a Management-Inline Option negotiation. ")


class _BcpConfigBCPacketIndicator_Type(Integer32):
    """Custom type bcpConfigBCPacketIndicator based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_BcpConfigBCPacketIndicator_Type.__name__ = "Integer32"
_BcpConfigBCPacketIndicator_Object = MibTableColumn
bcpConfigBCPacketIndicator = _BcpConfigBCPacketIndicator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 1, 2, 1, 14),
    _BcpConfigBCPacketIndicator_Type()
)
bcpConfigBCPacketIndicator.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bcpConfigBCPacketIndicator.setStatus("current")
if mibBuilder.loadTexts:
    bcpConfigBCPacketIndicator.setReference("Section 5.9 , Bridge-Control-Packet-Indicator, of RFC2878")
if mibBuilder.loadTexts:
    bcpConfigBCPacketIndicator.setDescription("The Bridge Control Packet Indicator configuration option permits the implementation to indicate support for Bridge Control Packet Indicator. When enabled the local BCP Entity initiates a Bridge Control Packet Indicator Option negotiation. ")
_CBcpMIBConformance_ObjectIdentity = ObjectIdentity
cBcpMIBConformance = _CBcpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 3)
)
_CBcpMIBCompliances_ObjectIdentity = ObjectIdentity
cBcpMIBCompliances = _CBcpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 3, 1)
)
_CBcpMIBGroups_ObjectIdentity = ObjectIdentity
cBcpMIBGroups = _CBcpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 3, 2)
)

# Managed Objects groups

cBcpMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 3, 2, 1)
)
cBcpMIBGroup.setObjects(
      *(("CISCO-BCP-MIB", "bcpOperStatus"),
        ("CISCO-BCP-MIB", "bcpConfigBridgeIdControl"),
        ("CISCO-BCP-MIB", "bcpConfigBridgeId"),
        ("CISCO-BCP-MIB", "bcpConfigLineIdControl"),
        ("CISCO-BCP-MIB", "bcpConfigLineId"),
        ("CISCO-BCP-MIB", "bcpConfigMacSupport"),
        ("CISCO-BCP-MIB", "bcpConfigMacType"),
        ("CISCO-BCP-MIB", "bcpConfigTinygram"),
        ("CISCO-BCP-MIB", "bcpConfigMacAddressControl"),
        ("CISCO-BCP-MIB", "bcpConfigMacAddress"),
        ("CISCO-BCP-MIB", "bcpConfigSpanTreeControl"),
        ("CISCO-BCP-MIB", "bcpConfigSpanTree"),
        ("CISCO-BCP-MIB", "bcpConfigIeee802dot1qTagged"),
        ("CISCO-BCP-MIB", "bcpConfigMgmtInline"),
        ("CISCO-BCP-MIB", "bcpConfigBCPacketIndicator"))
)
if mibBuilder.loadTexts:
    cBcpMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cBcpMIBGroup.setDescription("A collection of objects providing the configuration and operating status of the BCP entity.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cBcpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 275, 3, 1, 1)
)
cBcpMIBCompliance.setObjects(
    ("CISCO-BCP-MIB", "cBcpMIBGroup")
)
if mibBuilder.loadTexts:
    cBcpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cBcpMIBCompliance.setDescription("The compliance statement for entities which implement this Cisco BCP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BCP-MIB",
    **{"ciscoBcpMIB": ciscoBcpMIB,
       "ciscoBcpMIBObjects": ciscoBcpMIBObjects,
       "bcpOperTable": bcpOperTable,
       "bcpOperEntry": bcpOperEntry,
       "bcpOperStatus": bcpOperStatus,
       "bcpConfigTable": bcpConfigTable,
       "bcpConfigEntry": bcpConfigEntry,
       "bcpConfigBridgeIdControl": bcpConfigBridgeIdControl,
       "bcpConfigBridgeId": bcpConfigBridgeId,
       "bcpConfigLineIdControl": bcpConfigLineIdControl,
       "bcpConfigLineId": bcpConfigLineId,
       "bcpConfigMacSupport": bcpConfigMacSupport,
       "bcpConfigMacType": bcpConfigMacType,
       "bcpConfigTinygram": bcpConfigTinygram,
       "bcpConfigMacAddressControl": bcpConfigMacAddressControl,
       "bcpConfigMacAddress": bcpConfigMacAddress,
       "bcpConfigSpanTreeControl": bcpConfigSpanTreeControl,
       "bcpConfigSpanTree": bcpConfigSpanTree,
       "bcpConfigIeee802dot1qTagged": bcpConfigIeee802dot1qTagged,
       "bcpConfigMgmtInline": bcpConfigMgmtInline,
       "bcpConfigBCPacketIndicator": bcpConfigBCPacketIndicator,
       "cBcpMIBConformance": cBcpMIBConformance,
       "cBcpMIBCompliances": cBcpMIBCompliances,
       "cBcpMIBCompliance": cBcpMIBCompliance,
       "cBcpMIBGroups": cBcpMIBGroups,
       "cBcpMIBGroup": cBcpMIBGroup}
)

# SNMP MIB module (CISCO-MGX82XX-RPM-CONN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-RPM-CONN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:49 2026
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

(rpmChanGrp,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "rpmChanGrp")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoMgx82xxRpmConnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 62)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmConnMIB.setRevisions(
        ("2002-09-08 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmConnMIB.setLastUpdated("200209080000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmConnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmConnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxRpmConnMIB.setDescription("The connection MIB module for RPM(Router Blade) service module in MGX8250/MGX8230 products. The 'channel' and 'connection' and 'connection endpoint' mean same in this MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RpmNsapAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20

    if mibBuilder.loadTexts:
        description = "ATM address used by the networking entity. The only address type presently supported is NSAP (20 octets)"


# MIB Managed Objects in the order of their OIDs

_RpmChanGrpTable_Object = MibTable
rpmChanGrpTable = _RpmChanGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1)
)
if mibBuilder.loadTexts:
    rpmChanGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanGrpTable.setDescription("This table contains endpoint configuration information for connections applicable to RPM service module.")
_RpmChanGrpEntry_Object = MibTableRow
rpmChanGrpEntry = _RpmChanGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1)
)
rpmChanGrpEntry.setIndexNames(
    (0, "CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanSlotNum"),
    (0, "CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanNum"),
)
if mibBuilder.loadTexts:
    rpmChanGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanGrpEntry.setDescription("An entry for logical channel. Each entry corresponds to a connection endpoint identified by Slot number and channel number.")


class _RpmChanSlotNum_Type(Integer32):
    """Custom type rpmChanSlotNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_RpmChanSlotNum_Type.__name__ = "Integer32"
_RpmChanSlotNum_Object = MibTableColumn
rpmChanSlotNum = _RpmChanSlotNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 1),
    _RpmChanSlotNum_Type()
)
rpmChanSlotNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanSlotNum.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanSlotNum.setDescription("Specifies the slot number of the RPM card.")
_RpmChanInterface_Type = Integer32
_RpmChanInterface_Object = MibTableColumn
rpmChanInterface = _RpmChanInterface_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 2),
    _RpmChanInterface_Type()
)
rpmChanInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanInterface.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanInterface.setDescription("This is the RPM's backplane interface. Currently there is only one interface.")


class _RpmChanNum_Type(Integer32):
    """Custom type rpmChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4095),
    )


_RpmChanNum_Type.__name__ = "Integer32"
_RpmChanNum_Object = MibTableColumn
rpmChanNum = _RpmChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 3),
    _RpmChanNum_Type()
)
rpmChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanNum.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanNum.setDescription("This object identifies the channel number. This is also called Logical Connection Number(LCN). This is a unique number which identifies a connection. The LCN maps VPI and VCI. For VCC, VCI range is 1..3825, and LCN range is 16..3840. LCN = VCI + 16. For VPC, VPI range is 1..255 and LCN range is 3841..4095. LCN = VPI + 3840.")


class _RpmChanRowStatus_Type(Integer32):
    """Custom type rpmChanRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("del", 2),
          ("mod", 3))
    )


_RpmChanRowStatus_Type.__name__ = "Integer32"
_RpmChanRowStatus_Object = MibTableColumn
rpmChanRowStatus = _RpmChanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 4),
    _RpmChanRowStatus_Type()
)
rpmChanRowStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRowStatus.setDescription("This indicates the status of this channel. add(1) : Channel is added. del(2) : channel is deleted. mod(3) : Set to this value before modifying objects related to connection endpoints.")


class _RpmChanVcd_Type(Integer32):
    """Custom type rpmChanVcd based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_RpmChanVcd_Type.__name__ = "Integer32"
_RpmChanVcd_Object = MibTableColumn
rpmChanVcd = _RpmChanVcd_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 5),
    _RpmChanVcd_Type()
)
rpmChanVcd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanVcd.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanVcd.setDescription("Virtual Circuit Descriptor. A unique number which identifies a connection.")


class _RpmChanVpi_Type(Integer32):
    """Custom type rpmChanVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RpmChanVpi_Type.__name__ = "Integer32"
_RpmChanVpi_Object = MibTableColumn
rpmChanVpi = _RpmChanVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 6),
    _RpmChanVpi_Type()
)
rpmChanVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanVpi.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanVpi.setDescription("The VPI value for this channel. For VPC, VPI range is 1..255 and LCN range is 3841..4095. LCN = VPI + 3840")


class _RpmChanVci_Type(Integer32):
    """Custom type rpmChanVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RpmChanVci_Type.__name__ = "Integer32"
_RpmChanVci_Object = MibTableColumn
rpmChanVci = _RpmChanVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 7),
    _RpmChanVci_Type()
)
rpmChanVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanVci.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanVci.setDescription("The VCI value for this channel. For VCC, VCI range is 1..3825, and LCN range is 16..3840. LCN = VCI + 16.")


class _RpmChanSubInterface_Type(Integer32):
    """Custom type rpmChanSubInterface based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_RpmChanSubInterface_Type.__name__ = "Integer32"
_RpmChanSubInterface_Object = MibTableColumn
rpmChanSubInterface = _RpmChanSubInterface_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 8),
    _RpmChanSubInterface_Type()
)
rpmChanSubInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanSubInterface.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanSubInterface.setDescription("This is the RPM's backplane sub-interface.")


class _RpmChanLocalVpi_Type(Integer32):
    """Custom type rpmChanLocalVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RpmChanLocalVpi_Type.__name__ = "Integer32"
_RpmChanLocalVpi_Object = MibTableColumn
rpmChanLocalVpi = _RpmChanLocalVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 9),
    _RpmChanLocalVpi_Type()
)
rpmChanLocalVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanLocalVpi.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanLocalVpi.setDescription("This VPI together with the local VCI and NSAP represents the local end point in this connection. The VPI value is zero for rpmChanConnType value of vcc(2).")


class _RpmChanLocalVci_Type(Integer32):
    """Custom type rpmChanLocalVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RpmChanLocalVci_Type.__name__ = "Integer32"
_RpmChanLocalVci_Object = MibTableColumn
rpmChanLocalVci = _RpmChanLocalVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 10),
    _RpmChanLocalVci_Type()
)
rpmChanLocalVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanLocalVci.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanLocalVci.setDescription("This VCI together with the local VPI and NSAP represents the local end point in this connection.")
_RpmChanLocalNsap_Type = RpmNsapAddress
_RpmChanLocalNsap_Object = MibTableColumn
rpmChanLocalNsap = _RpmChanLocalNsap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 11),
    _RpmChanLocalNsap_Type()
)
rpmChanLocalNsap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanLocalNsap.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanLocalNsap.setDescription("This object identifies the local NSAP address. The bytes are mapped as follows: prefix : 13 bytes Cisco ID : 2 bytes Reserved : 2 bytes Slot/Port : 2 bytes[5 bit slot, 11 bits port] Selector : 1 byte. Of the 13 bytes for the node name, only the first 8 bytes are used. If the node name is n (0 < n < 8) bytes long, the node name must be left justified ( Bytes 1 to n contain the node name and bytes (n+1) to 8 must be 0 ). Bytes 9-13 must be always 0.")


class _RpmChanRemoteVpi_Type(Integer32):
    """Custom type rpmChanRemoteVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RpmChanRemoteVpi_Type.__name__ = "Integer32"
_RpmChanRemoteVpi_Object = MibTableColumn
rpmChanRemoteVpi = _RpmChanRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 12),
    _RpmChanRemoteVpi_Type()
)
rpmChanRemoteVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRemoteVpi.setDescription("This VPI together with the remote VCI and NSAP represents the remote end point in this connection.")


class _RpmChanRemoteVci_Type(Integer32):
    """Custom type rpmChanRemoteVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RpmChanRemoteVci_Type.__name__ = "Integer32"
_RpmChanRemoteVci_Object = MibTableColumn
rpmChanRemoteVci = _RpmChanRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 13),
    _RpmChanRemoteVci_Type()
)
rpmChanRemoteVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRemoteVci.setDescription("This VCI together with the remote VPI and NSAP represents the remote end point in this connection.")
_RpmChanRemoteNsap_Type = RpmNsapAddress
_RpmChanRemoteNsap_Object = MibTableColumn
rpmChanRemoteNsap = _RpmChanRemoteNsap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 14),
    _RpmChanRemoteNsap_Type()
)
rpmChanRemoteNsap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRemoteNsap.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRemoteNsap.setDescription("This object identifies the remote NSAP address. The bytes are mapped as follows: prefix : 13 bytes Cisco ID : 2 bytes Reserved : 2 bytes Slot/Port : 2 bytes[5 bit slot, 11 bits port] Selector : 1 byte.")


class _RpmChanType_Type(Integer32):
    """Custom type rpmChanType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("svc", 1),
          ("pvc", 2),
          ("spvc", 3))
    )


_RpmChanType_Type.__name__ = "Integer32"
_RpmChanType_Object = MibTableColumn
rpmChanType = _RpmChanType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 15),
    _RpmChanType_Type()
)
rpmChanType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanType.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanType.setDescription("This object identifies the channel type svc(1) : Switched Virtual Connection pvc(2) : Permanent Virtual Connection spvc(3) : Soft PVC.")


class _RpmChanConnType_Type(Integer32):
    """Custom type rpmChanConnType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vpc", 1),
          ("vcc", 2))
    )


_RpmChanConnType_Type.__name__ = "Integer32"
_RpmChanConnType_Object = MibTableColumn
rpmChanConnType = _RpmChanConnType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 16),
    _RpmChanConnType_Type()
)
rpmChanConnType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanConnType.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanConnType.setDescription("This specifies the connection type vpc(1) : Virtual Path Connection vcc(1) : Virtual Channel Connection")


class _RpmChanServiceType_Type(Integer32):
    """Custom type rpmChanServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("cbr", 1),
          ("vbr", 2),
          ("ubr", 4),
          ("atfr", 5),
          ("abrstd", 6),
          ("abrfst", 7))
    )


_RpmChanServiceType_Type.__name__ = "Integer32"
_RpmChanServiceType_Object = MibTableColumn
rpmChanServiceType = _RpmChanServiceType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 17),
    _RpmChanServiceType_Type()
)
rpmChanServiceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanServiceType.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanServiceType.setDescription("This object identifies the connection service type. cbr (1) : Constant Bit Rate vbr (2) : Variable Bit Rate ubr (4) : Unspecified Bit Rate atfr (5) : ATM Frame Relay abrstd (6) : Standard ABR abrfst (7) : foresight ABR.")


class _RpmChanMastership_Type(Integer32):
    """Custom type rpmChanMastership based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("master", 1),
          ("slave", 2),
          ("unknown", 3))
    )


_RpmChanMastership_Type.__name__ = "Integer32"
_RpmChanMastership_Object = MibTableColumn
rpmChanMastership = _RpmChanMastership_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 18),
    _RpmChanMastership_Type()
)
rpmChanMastership.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanMastership.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanMastership.setDescription("This specifies which end of the connection is the master. This is used by PXM to determine if this end point is master or slave.")


class _RpmChanRtePriority_Type(Integer32):
    """Custom type rpmChanRtePriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_RpmChanRtePriority_Type.__name__ = "Integer32"
_RpmChanRtePriority_Object = MibTableColumn
rpmChanRtePriority = _RpmChanRtePriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 19),
    _RpmChanRtePriority_Type()
)
rpmChanRtePriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRtePriority.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRtePriority.setDescription("This is also known as class of service, it is used by PXM to determine how important this connection is when selecting connections to route.")


class _RpmChanMaxCost_Type(Integer32):
    """Custom type rpmChanMaxCost based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_RpmChanMaxCost_Type.__name__ = "Integer32"
_RpmChanMaxCost_Object = MibTableColumn
rpmChanMaxCost = _RpmChanMaxCost_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 20),
    _RpmChanMaxCost_Type()
)
rpmChanMaxCost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanMaxCost.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanMaxCost.setDescription("Maximum allowed cost. It is related to Cost Based Routing. This is used by PXM so that it won't choose a path with a cost greater than this configured level.")


class _RpmChanRestrictTrkType_Type(Integer32):
    """Custom type rpmChanRestrictTrkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noRestriction", 1),
          ("terrestrialTrunk", 2),
          ("satelliteTrunk", 3))
    )


_RpmChanRestrictTrkType_Type.__name__ = "Integer32"
_RpmChanRestrictTrkType_Object = MibTableColumn
rpmChanRestrictTrkType = _RpmChanRestrictTrkType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 21),
    _RpmChanRestrictTrkType_Type()
)
rpmChanRestrictTrkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRestrictTrkType.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRestrictTrkType.setDescription("Restricted trunk type for routing, used by PXM. It specifies that the connection either cannot be routed over satellite trunks or terrestrial trunks, or it can be on any type of trunk.")


class _RpmChanPCR_Type(Integer32):
    """Custom type rpmChanPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 353208),
    )


_RpmChanPCR_Type.__name__ = "Integer32"
_RpmChanPCR_Object = MibTableColumn
rpmChanPCR = _RpmChanPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 22),
    _RpmChanPCR_Type()
)
rpmChanPCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanPCR.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanPCR.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    rpmChanPCR.setDescription("Peak cell rate.(in cells per sec.)")


class _RpmChanRemotePCR_Type(Integer32):
    """Custom type rpmChanRemotePCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 353208),
    )


_RpmChanRemotePCR_Type.__name__ = "Integer32"
_RpmChanRemotePCR_Object = MibTableColumn
rpmChanRemotePCR = _RpmChanRemotePCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 23),
    _RpmChanRemotePCR_Type()
)
rpmChanRemotePCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRemotePCR.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRemotePCR.setDescription("Peak cell rate of the remote endpoint of the connection. If not set, its value will be same as the value of rpmChanPCR.")


class _RpmChanMCR_Type(Integer32):
    """Custom type rpmChanMCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 353208),
    )


_RpmChanMCR_Type.__name__ = "Integer32"
_RpmChanMCR_Object = MibTableColumn
rpmChanMCR = _RpmChanMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 24),
    _RpmChanMCR_Type()
)
rpmChanMCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanMCR.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanMCR.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    rpmChanMCR.setDescription("Minimum cell rate.(in cells per sec.).")


class _RpmChanRemoteMCR_Type(Integer32):
    """Custom type rpmChanRemoteMCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 353208),
    )


_RpmChanRemoteMCR_Type.__name__ = "Integer32"
_RpmChanRemoteMCR_Object = MibTableColumn
rpmChanRemoteMCR = _RpmChanRemoteMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 25),
    _RpmChanRemoteMCR_Type()
)
rpmChanRemoteMCR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRemoteMCR.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRemoteMCR.setDescription("Minimum cell rate of the remote endpoint. If this is not set, its value will be same as value of rpmChanMCR.")


class _RpmChanPercentUtil_Type(Integer32):
    """Custom type rpmChanPercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_RpmChanPercentUtil_Type.__name__ = "Integer32"
_RpmChanPercentUtil_Object = MibTableColumn
rpmChanPercentUtil = _RpmChanPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 26),
    _RpmChanPercentUtil_Type()
)
rpmChanPercentUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanPercentUtil.setDescription("This is the expected long-term utilization of the channel by this end-point.")


class _RpmChanRemotePercentUtil_Type(Integer32):
    """Custom type rpmChanRemotePercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_RpmChanRemotePercentUtil_Type.__name__ = "Integer32"
_RpmChanRemotePercentUtil_Object = MibTableColumn
rpmChanRemotePercentUtil = _RpmChanRemotePercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 27),
    _RpmChanRemotePercentUtil_Type()
)
rpmChanRemotePercentUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanRemotePercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanRemotePercentUtil.setDescription("This is the expected long-term utilization of the channel by the other end-point. If this is not specified in the connection setup request, it'll be set to be the same as the local end.")


class _RpmChanEncapType_Type(Integer32):
    """Custom type rpmChanEncapType based on Integer32"""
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("aal5snap", 1),
          ("aal34smds", 2),
          ("aal5nlpid", 3),
          ("qsaal", 4),
          ("ilmi", 5),
          ("aal5muxXNS", 6),
          ("aal5muxIP", 7),
          ("aal5muxVINES", 8),
          ("aal5muxDECNET", 9),
          ("aal5muxNOVELL1", 10),
          ("ppp", 11),
          ("unknown", 12))
    )


_RpmChanEncapType_Type.__name__ = "Integer32"
_RpmChanEncapType_Object = MibTableColumn
rpmChanEncapType = _RpmChanEncapType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 28),
    _RpmChanEncapType_Type()
)
rpmChanEncapType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanEncapType.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanEncapType.setDescription("This object identifies the ATM adaptation layer (AAL) and Encapsulation type. aal5snap - LLC/SNAP precedes the protocol datagram. aal34smds - Encapsulation for SMDS network. aal5nlpid - Encapsulation that allows ATM interfaces to interoperate with HSSI. qsaal - signaling type PVC used for setting up or tearing down SVCs. ilmi - used to set up communication with ILMI. aal5mux[protocol] - a MUX-type Virtual circuit. ppp - PPP over ATM. The Encapsulation types aal34smds, qsaal and ilmi are not supported.")


class _RpmChanMidLow_Type(Integer32):
    """Custom type rpmChanMidLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_RpmChanMidLow_Type.__name__ = "Integer32"
_RpmChanMidLow_Object = MibTableColumn
rpmChanMidLow = _RpmChanMidLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 29),
    _RpmChanMidLow_Type()
)
rpmChanMidLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanMidLow.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanMidLow.setDescription("Starting Message Identifier Number for this PVC.")


class _RpmChanMidHigh_Type(Integer32):
    """Custom type rpmChanMidHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_RpmChanMidHigh_Type.__name__ = "Integer32"
_RpmChanMidHigh_Object = MibTableColumn
rpmChanMidHigh = _RpmChanMidHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 30),
    _RpmChanMidHigh_Type()
)
rpmChanMidHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanMidHigh.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanMidHigh.setDescription("Ending Message Identifier Number for this PVC.")


class _RpmChanBurstSize_Type(Integer32):
    """Custom type rpmChanBurstSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RpmChanBurstSize_Type.__name__ = "Integer32"
_RpmChanBurstSize_Object = MibTableColumn
rpmChanBurstSize = _RpmChanBurstSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 31),
    _RpmChanBurstSize_Type()
)
rpmChanBurstSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanBurstSize.setDescription("The Maximum number of ATM cells the virtual circuit can transmit.")


class _RpmChanInArpFreq_Type(Integer32):
    """Custom type rpmChanInArpFreq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_RpmChanInArpFreq_Type.__name__ = "Integer32"
_RpmChanInArpFreq_Object = MibTableColumn
rpmChanInArpFreq = _RpmChanInArpFreq_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 32),
    _RpmChanInArpFreq_Type()
)
rpmChanInArpFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanInArpFreq.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanInArpFreq.setUnits("minutes")
if mibBuilder.loadTexts:
    rpmChanInArpFreq.setDescription("Specifies how often Inverse ARP datagrams will be sent on this virtual circuit. The value zero will disable the IN-ARP for this channel. This object is supported only for the value of rpmChanEncapType = aal5snap.")


class _RpmChanOAMloopback_Type(Integer32):
    """Custom type rpmChanOAMloopback based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_RpmChanOAMloopback_Type.__name__ = "Integer32"
_RpmChanOAMloopback_Object = MibTableColumn
rpmChanOAMloopback = _RpmChanOAMloopback_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 33),
    _RpmChanOAMloopback_Type()
)
rpmChanOAMloopback.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanOAMloopback.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanOAMloopback.setUnits("seconds")
if mibBuilder.loadTexts:
    rpmChanOAMloopback.setDescription("This object specifies how often to generate an OAM F5 loopback cell from this virtual circuit. The value zero will disable generation of OAM F5 loopback cells.")


class _RpmChanState_Type(Integer32):
    """Custom type rpmChanState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("active", 2),
          ("failed", 3))
    )


_RpmChanState_Type.__name__ = "Integer32"
_RpmChanState_Object = MibTableColumn
rpmChanState = _RpmChanState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 34),
    _RpmChanState_Type()
)
rpmChanState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanState.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanState.setDescription("This indicates the status of this channel. 1 ==> notConfigured 2 ==> active 3 ==> failed. Currently 'failed' state is not supported. When the channel is not added, the state is notConfigured.")
_RpmChanVirtualTemplate_Type = Integer32
_RpmChanVirtualTemplate_Object = MibTableColumn
rpmChanVirtualTemplate = _RpmChanVirtualTemplate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 35),
    _RpmChanVirtualTemplate_Type()
)
rpmChanVirtualTemplate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanVirtualTemplate.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanVirtualTemplate.setDescription("Specifies the Virtual Template used for CISCO PPP. If it is not using Virtual Template then this value is zero.")
_RpmChanAbrRDF_Type = Integer32
_RpmChanAbrRDF_Object = MibTableColumn
rpmChanAbrRDF = _RpmChanAbrRDF_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 36),
    _RpmChanAbrRDF_Type()
)
rpmChanAbrRDF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanAbrRDF.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanAbrRDF.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    rpmChanAbrRDF.setDescription("This is valid only for ABR Service Type. Rate Decrease Factor: Controls the rate decrease which occurs when backward RM-cells with CI=1 are received. Larger values lead to faster rate decrease.")
_RpmChanAbrRIF_Type = Integer32
_RpmChanAbrRIF_Object = MibTableColumn
rpmChanAbrRIF = _RpmChanAbrRIF_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 10, 1, 1, 1, 37),
    _RpmChanAbrRIF_Type()
)
rpmChanAbrRIF.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rpmChanAbrRIF.setStatus("current")
if mibBuilder.loadTexts:
    rpmChanAbrRIF.setReference("ATM Forum Traffic Management Specification Version 4.0 Section 5.10.2")
if mibBuilder.loadTexts:
    rpmChanAbrRIF.setDescription("This is valid only for ABR Service Type. Rate Increase Factor: Controls the rate increase which occurs when a backward RM-cell is received with CI=0 and NI=0. Larger values lead to faster rate increase.")
_CmrConnMIBConformance_ObjectIdentity = ObjectIdentity
cmrConnMIBConformance = _CmrConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 62, 2)
)
_CmrConnMIBCompliances_ObjectIdentity = ObjectIdentity
cmrConnMIBCompliances = _CmrConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 62, 2, 1)
)
_CmrConnMIBGroups_ObjectIdentity = ObjectIdentity
cmrConnMIBGroups = _CmrConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 62, 2, 2)
)

# Managed Objects groups

cmrConnConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 62, 2, 2, 1)
)
cmrConnConfGroup.setObjects(
      *(("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanSlotNum"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanInterface"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanNum"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRowStatus"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanVcd"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanVpi"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanVci"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanSubInterface"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanLocalVpi"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanLocalVci"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanLocalNsap"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRemoteVpi"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRemoteVci"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRemoteNsap"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanType"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanConnType"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanServiceType"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanMastership"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRtePriority"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanMaxCost"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRestrictTrkType"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanPCR"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRemotePCR"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanMCR"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRemoteMCR"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanPercentUtil"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanRemotePercentUtil"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanMidLow"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanMidHigh"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanBurstSize"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanEncapType"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanInArpFreq"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanOAMloopback"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanState"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanVirtualTemplate"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanAbrRDF"),
        ("CISCO-MGX82XX-RPM-CONN-MIB", "rpmChanAbrRIF"))
)
if mibBuilder.loadTexts:
    cmrConnConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmrConnConfGroup.setDescription("The objects related to Connections on RPM card.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmrConnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 62, 2, 1, 1)
)
cmrConnMIBCompliance.setObjects(
    ("CISCO-MGX82XX-RPM-CONN-MIB", "cmrConnConfGroup")
)
if mibBuilder.loadTexts:
    cmrConnMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmrConnMIBCompliance.setDescription("The compliance statement for the Cisco MGX RPM connection management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-RPM-CONN-MIB",
    **{"RpmNsapAddress": RpmNsapAddress,
       "rpmChanGrpTable": rpmChanGrpTable,
       "rpmChanGrpEntry": rpmChanGrpEntry,
       "rpmChanSlotNum": rpmChanSlotNum,
       "rpmChanInterface": rpmChanInterface,
       "rpmChanNum": rpmChanNum,
       "rpmChanRowStatus": rpmChanRowStatus,
       "rpmChanVcd": rpmChanVcd,
       "rpmChanVpi": rpmChanVpi,
       "rpmChanVci": rpmChanVci,
       "rpmChanSubInterface": rpmChanSubInterface,
       "rpmChanLocalVpi": rpmChanLocalVpi,
       "rpmChanLocalVci": rpmChanLocalVci,
       "rpmChanLocalNsap": rpmChanLocalNsap,
       "rpmChanRemoteVpi": rpmChanRemoteVpi,
       "rpmChanRemoteVci": rpmChanRemoteVci,
       "rpmChanRemoteNsap": rpmChanRemoteNsap,
       "rpmChanType": rpmChanType,
       "rpmChanConnType": rpmChanConnType,
       "rpmChanServiceType": rpmChanServiceType,
       "rpmChanMastership": rpmChanMastership,
       "rpmChanRtePriority": rpmChanRtePriority,
       "rpmChanMaxCost": rpmChanMaxCost,
       "rpmChanRestrictTrkType": rpmChanRestrictTrkType,
       "rpmChanPCR": rpmChanPCR,
       "rpmChanRemotePCR": rpmChanRemotePCR,
       "rpmChanMCR": rpmChanMCR,
       "rpmChanRemoteMCR": rpmChanRemoteMCR,
       "rpmChanPercentUtil": rpmChanPercentUtil,
       "rpmChanRemotePercentUtil": rpmChanRemotePercentUtil,
       "rpmChanEncapType": rpmChanEncapType,
       "rpmChanMidLow": rpmChanMidLow,
       "rpmChanMidHigh": rpmChanMidHigh,
       "rpmChanBurstSize": rpmChanBurstSize,
       "rpmChanInArpFreq": rpmChanInArpFreq,
       "rpmChanOAMloopback": rpmChanOAMloopback,
       "rpmChanState": rpmChanState,
       "rpmChanVirtualTemplate": rpmChanVirtualTemplate,
       "rpmChanAbrRDF": rpmChanAbrRDF,
       "rpmChanAbrRIF": rpmChanAbrRIF,
       "ciscoMgx82xxRpmConnMIB": ciscoMgx82xxRpmConnMIB,
       "cmrConnMIBConformance": cmrConnMIBConformance,
       "cmrConnMIBCompliances": cmrConnMIBCompliances,
       "cmrConnMIBCompliance": cmrConnMIBCompliance,
       "cmrConnMIBGroups": cmrConnMIBGroups,
       "cmrConnConfGroup": cmrConnConfGroup}
)

# SNMP MIB module (CISCO-WAN-BBIF-ATM-CONN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-BBIF-ATM-CONN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:38 2026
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

(bbChanCnfGrp,
 bbChanStateGrp) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "bbChanCnfGrp",
    "bbChanStateGrp")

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

ciscoWanBbifAtmConnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 35)
)
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnMIB.setRevisions(
        ("2002-09-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnMIB.setLastUpdated("200209090000Z")
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanBbifAtmConnMIB.setDescription("The MIB module to configure the ATM Connections on a broad band interface in PXM1 Service module.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IfNsapAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20

    if mibBuilder.loadTexts:
        description = "ATM address used by the networking entity. The only address type presently supported is NSAP (20 octets)"


# MIB Managed Objects in the order of their OIDs

_BbChanCnfGrpTable_Object = MibTable
bbChanCnfGrpTable = _BbChanCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1)
)
if mibBuilder.loadTexts:
    bbChanCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCnfGrpTable.setDescription(" The Broadband Channel config table is for a channel on logical interface. There will an entry for each of the channel added on the logical partition of the physical line. Following parameters are needed if the connection is from a PXM user port and policing is enabled. These apply to connection on PXM lines confiured as user port only. PCR/CDVT is used for GCRA1 and SCR/MBS is used for GCRA2 UpcEnable UpcPCR UpcCDVT UpcSCRPolicing for CBR conns. UpcPCR0 UpcCDVT0 for non CBR conns. UpcSCR UpcMBS")
_BbChanCnfGrpEntry_Object = MibTableRow
bbChanCnfGrpEntry = _BbChanCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1)
)
bbChanCnfGrpEntry.setIndexNames(
    (0, "CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanCnfNum"),
)
if mibBuilder.loadTexts:
    bbChanCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCnfGrpEntry.setDescription("The config table is for logical channel.")


class _BbChanCnfNum_Type(Integer32):
    """Custom type bbChanCnfNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4111),
    )


_BbChanCnfNum_Type.__name__ = "Integer32"
_BbChanCnfNum_Object = MibTableColumn
bbChanCnfNum = _BbChanCnfNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 1),
    _BbChanCnfNum_Type()
)
bbChanCnfNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanCnfNum.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCnfNum.setDescription(" This identifies a channel on the PXM logical interface, used as PXM port. ")


class _BbChanRowStatus_Type(Integer32):
    """Custom type bbChanRowStatus based on Integer32"""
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
          ("delete", 2),
          ("modify", 3))
    )


_BbChanRowStatus_Type.__name__ = "Integer32"
_BbChanRowStatus_Object = MibTableColumn
bbChanRowStatus = _BbChanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 2),
    _BbChanRowStatus_Type()
)
bbChanRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRowStatus.setDescription("This object is used for adding/deleting/modifying entries in the table. add(1) : Adds the entry. delete(2) : Deletes the entry modify(3) : Set this before modifying any entries in the table. Following parameters need to be available before creating the entry: bbChanConnType, bbChanServiceType.")


class _BbChanConnType_Type(Integer32):
    """Custom type bbChanConnType based on Integer32"""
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


_BbChanConnType_Type.__name__ = "Integer32"
_BbChanConnType_Object = MibTableColumn
bbChanConnType = _BbChanConnType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 3),
    _BbChanConnType_Type()
)
bbChanConnType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanConnType.setStatus("current")
if mibBuilder.loadTexts:
    bbChanConnType.setDescription("This specifies the connection type vpc(1) : Virtual Path Connection vcc(2) : Virtual Channel Connection This object can not be modified once the connection is created.")


class _BbChanServiceType_Type(Integer32):
    """Custom type bbChanServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("cbr", 1),
          ("vbr", 2),
          ("abr", 3),
          ("ubr", 4),
          ("vbr-rt", 5))
    )


_BbChanServiceType_Type.__name__ = "Integer32"
_BbChanServiceType_Object = MibTableColumn
bbChanServiceType = _BbChanServiceType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 4),
    _BbChanServiceType_Type()
)
bbChanServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanServiceType.setStatus("current")
if mibBuilder.loadTexts:
    bbChanServiceType.setDescription(" This specifies the service type cbr(1) : Constant Bit Rate vbr(2) : Variable Bit Rate abr(3) : Available Bit Rate ubr(4) : Unspecified Bit Rate vbr-rt(5): Variable Bit Rate - Real Time This object can not be modified once the connection is created.")


class _BbChanConnDesc_Type(DisplayString):
    """Custom type bbChanConnDesc based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_BbChanConnDesc_Type.__name__ = "DisplayString"
_BbChanConnDesc_Object = MibTableColumn
bbChanConnDesc = _BbChanConnDesc_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 5),
    _BbChanConnDesc_Type()
)
bbChanConnDesc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanConnDesc.setStatus("current")
if mibBuilder.loadTexts:
    bbChanConnDesc.setDescription("A string that has been defined to give a descriptive name to the connection.")


class _BbChanSvcFlag_Type(Integer32):
    """Custom type bbChanSvcFlag based on Integer32"""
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


_BbChanSvcFlag_Type.__name__ = "Integer32"
_BbChanSvcFlag_Object = MibTableColumn
bbChanSvcFlag = _BbChanSvcFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 6),
    _BbChanSvcFlag_Type()
)
bbChanSvcFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanSvcFlag.setStatus("current")
if mibBuilder.loadTexts:
    bbChanSvcFlag.setDescription("This specifies the connection type svc(1) : SVC connection pvc(2) : PVC connection, used by PAR(Portable Auto Route) spvc(3) : Soft PVC connection, used by PNNI")
_BbChanSvcConnId_Type = Integer32
_BbChanSvcConnId_Object = MibTableColumn
bbChanSvcConnId = _BbChanSvcConnId_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 7),
    _BbChanSvcConnId_Type()
)
bbChanSvcConnId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanSvcConnId.setStatus("current")
if mibBuilder.loadTexts:
    bbChanSvcConnId.setDescription("This connection ID is for future use Currently not supported.")


class _BbChanIfNum_Type(Integer32):
    """Custom type bbChanIfNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_BbChanIfNum_Type.__name__ = "Integer32"
_BbChanIfNum_Object = MibTableColumn
bbChanIfNum = _BbChanIfNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 8),
    _BbChanIfNum_Type()
)
bbChanIfNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanIfNum.setStatus("current")
if mibBuilder.loadTexts:
    bbChanIfNum.setDescription("Channel's logical Interface from which traffic of the connection will be received.")


class _BbChanVpi_Type(Integer32):
    """Custom type bbChanVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_BbChanVpi_Type.__name__ = "Integer32"
_BbChanVpi_Object = MibTableColumn
bbChanVpi = _BbChanVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 9),
    _BbChanVpi_Type()
)
bbChanVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanVpi.setStatus("current")
if mibBuilder.loadTexts:
    bbChanVpi.setDescription("VPI for the connection.")


class _BbChanVci_Type(Integer32):
    """Custom type bbChanVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_BbChanVci_Type.__name__ = "Integer32"
_BbChanVci_Object = MibTableColumn
bbChanVci = _BbChanVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 10),
    _BbChanVci_Type()
)
bbChanVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanVci.setStatus("current")
if mibBuilder.loadTexts:
    bbChanVci.setDescription("VCI for the connection.")


class _BbChanUpcEnable_Type(Integer32):
    """Custom type bbChanUpcEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_BbChanUpcEnable_Type.__name__ = "Integer32"
_BbChanUpcEnable_Object = MibTableColumn
bbChanUpcEnable = _BbChanUpcEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 11),
    _BbChanUpcEnable_Type()
)
bbChanUpcEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcEnable.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcEnable.setDescription("enables/disables UPC for Ingress cells.")


class _BbChanUpcPCR_Type(Integer32):
    """Custom type bbChanUpcPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 1412832),
    )


_BbChanUpcPCR_Type.__name__ = "Integer32"
_BbChanUpcPCR_Object = MibTableColumn
bbChanUpcPCR = _BbChanUpcPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 12),
    _BbChanUpcPCR_Type()
)
bbChanUpcPCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcPCR.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcPCR.setDescription("PCR(0+1), Peak Cell Rate, specifies an upper bound on rate at which traffic can be submitted on an ATM connection. This object applies to the First Leaky Bucket for leaving cells with Cell Loss Priority of 0 or 1. . Units: cells per second. . Applicable connection types: UBR, CBR, VBR, ABR . Default: 50 . Ranges: T3 : 50-96000 E3 : 50-80000 OC3 : 50-353208 OC12: 50-1412832 PCR is used for GCRA1.")


class _BbChanUpcCDVT_Type(Integer32):
    """Custom type bbChanUpcCDVT based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5000000),
    )


_BbChanUpcCDVT_Type.__name__ = "Integer32"
_BbChanUpcCDVT_Object = MibTableColumn
bbChanUpcCDVT = _BbChanUpcCDVT_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 13),
    _BbChanUpcCDVT_Type()
)
bbChanUpcCDVT.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcCDVT.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcCDVT.setDescription("Compliant Cell Delay Variation. Also known as CDVT(0+1), Cell Delay Variation Tolerance, which specifies the maximum time period for accumulated violations of cell-arrival time parameters. This object applies to the First Leaky bucket for cells with Cell Loss Priority of 0 or 1. . Units: microseconds. . Applicable connection types: UBR, CBR, VBR, ABR . Default: CBR: 10000 Others: 250000 ")


class _BbChanUpcSCR_Type(Integer32):
    """Custom type bbChanUpcSCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1412832),
    )


_BbChanUpcSCR_Type.__name__ = "Integer32"
_BbChanUpcSCR_Object = MibTableColumn
bbChanUpcSCR = _BbChanUpcSCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 14),
    _BbChanUpcSCR_Type()
)
bbChanUpcSCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcSCR.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcSCR.setDescription(" SCR, Sustainable Cell Rate, is an upper bound on the conforming average rate of an ATM connection, over time scales which are long relative to those for which the PCR is defined. Enforcement of this bound by the UPC could allow the network to allocate sufficient resources, but less than thos based on the PCR, and still ensure that the performance objectives (e.g., Cell Loss Ratio) can be achieved. . Units: cell per second. . Applicable connection types: . VBR, ABR . Ranges: T3 : 50-96000 E3 : 50-80000 OC3 : 50-353208 OC12: 50-1412832 . Default: 50 ")


class _BbChanUpcMBS_Type(Integer32):
    """Custom type bbChanUpcMBS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5000000),
    )


_BbChanUpcMBS_Type.__name__ = "Integer32"
_BbChanUpcMBS_Object = MibTableColumn
bbChanUpcMBS = _BbChanUpcMBS_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 15),
    _BbChanUpcMBS_Type()
)
bbChanUpcMBS.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcMBS.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcMBS.setDescription("Maximum Burst Size (MBS). Also known as Compliant Burst Size (CBS). . Units: cells . Applicable connection types: . VBR, ABR . Default: 1000 . Range : 1-5000000 ")


class _BbChanGcra1Action_Type(Integer32):
    """Custom type bbChanGcra1Action based on Integer32"""
    defaultValue = 4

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
        *(("noAction", 1),
          ("tagCells", 2),
          ("tagAndDiscard", 3),
          ("discardAllNonComformCells", 4))
    )


_BbChanGcra1Action_Type.__name__ = "Integer32"
_BbChanGcra1Action_Object = MibTableColumn
bbChanGcra1Action = _BbChanGcra1Action_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 16),
    _BbChanGcra1Action_Type()
)
bbChanGcra1Action.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanGcra1Action.setStatus("current")
if mibBuilder.loadTexts:
    bbChanGcra1Action.setDescription("GCRA1 Action. 1 = No Action 2 = Tag Untagged cells 3 = Tag untagged cells and discard tagged cells 4 = Discard all (0+1) non-comforming cells.")


class _BbChanGcra2Action_Type(Integer32):
    """Custom type bbChanGcra2Action based on Integer32"""
    defaultValue = 4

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
        *(("noAction", 1),
          ("tagCells", 2),
          ("tagAndDiscard", 3),
          ("discardAllNonComformCells", 4))
    )


_BbChanGcra2Action_Type.__name__ = "Integer32"
_BbChanGcra2Action_Object = MibTableColumn
bbChanGcra2Action = _BbChanGcra2Action_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 17),
    _BbChanGcra2Action_Type()
)
bbChanGcra2Action.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanGcra2Action.setStatus("current")
if mibBuilder.loadTexts:
    bbChanGcra2Action.setDescription("GCRA2 Action. 1 = No Action 2 = Tag Untagged cells 3 = Tag untagged cells and discard tagged cells 4 = Discard all (0+1) non-comforming cells.")


class _BbChanUpcSCRPolicing_Type(Integer32):
    """Custom type bbChanUpcSCRPolicing based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("clp0", 1),
          ("clp0and1", 2),
          ("off", 3))
    )


_BbChanUpcSCRPolicing_Type.__name__ = "Integer32"
_BbChanUpcSCRPolicing_Object = MibTableColumn
bbChanUpcSCRPolicing = _BbChanUpcSCRPolicing_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 18),
    _BbChanUpcSCRPolicing_Type()
)
bbChanUpcSCRPolicing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcSCRPolicing.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcSCRPolicing.setDescription("Selects SCR policing for CLP = 0 or all cells.")


class _BbChanEfciThreshold_Type(Integer32):
    """Custom type bbChanEfciThreshold based on Integer32"""
    defaultValue = 196608

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 491520),
    )


_BbChanEfciThreshold_Type.__name__ = "Integer32"
_BbChanEfciThreshold_Object = MibTableColumn
bbChanEfciThreshold = _BbChanEfciThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 19),
    _BbChanEfciThreshold_Type()
)
bbChanEfciThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanEfciThreshold.setStatus("current")
if mibBuilder.loadTexts:
    bbChanEfciThreshold.setDescription("Threshold above which EFCI bit is to be set. Default Value is 3/4 of max cell count.")


class _BbChanDiscardOption_Type(Integer32):
    """Custom type bbChanDiscardOption based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("clpHysteresis", 1),
          ("frameDiscard", 2))
    )


_BbChanDiscardOption_Type.__name__ = "Integer32"
_BbChanDiscardOption_Object = MibTableColumn
bbChanDiscardOption = _BbChanDiscardOption_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 20),
    _BbChanDiscardOption_Type()
)
bbChanDiscardOption.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanDiscardOption.setStatus("current")
if mibBuilder.loadTexts:
    bbChanDiscardOption.setDescription("Enable Frame Discard or CLP Hysteresis.")


class _BbChanFrmDiscardThreshold_Type(Integer32):
    """Custom type bbChanFrmDiscardThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 491520),
    )


_BbChanFrmDiscardThreshold_Type.__name__ = "Integer32"
_BbChanFrmDiscardThreshold_Object = MibTableColumn
bbChanFrmDiscardThreshold = _BbChanFrmDiscardThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 21),
    _BbChanFrmDiscardThreshold_Type()
)
bbChanFrmDiscardThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanFrmDiscardThreshold.setStatus("current")
if mibBuilder.loadTexts:
    bbChanFrmDiscardThreshold.setDescription("Ingress Frame Discard Threshold. Valid only when Ingress Frame Discard option is selected.")


class _BbChanClpHiThreshold_Type(Integer32):
    """Custom type bbChanClpHiThreshold based on Integer32"""
    defaultValue = 196608

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 491520),
    )


_BbChanClpHiThreshold_Type.__name__ = "Integer32"
_BbChanClpHiThreshold_Object = MibTableColumn
bbChanClpHiThreshold = _BbChanClpHiThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 22),
    _BbChanClpHiThreshold_Type()
)
bbChanClpHiThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanClpHiThreshold.setStatus("current")
if mibBuilder.loadTexts:
    bbChanClpHiThreshold.setDescription("Ingress CLP High Threshold. Default is 3/4 of max cell count.")


class _BbChanClpLoThreshold_Type(Integer32):
    """Custom type bbChanClpLoThreshold based on Integer32"""
    defaultValue = 131072

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 491520),
    )


_BbChanClpLoThreshold_Type.__name__ = "Integer32"
_BbChanClpLoThreshold_Object = MibTableColumn
bbChanClpLoThreshold = _BbChanClpLoThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 23),
    _BbChanClpLoThreshold_Type()
)
bbChanClpLoThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanClpLoThreshold.setStatus("current")
if mibBuilder.loadTexts:
    bbChanClpLoThreshold.setDescription("Ingress CLP Low Threshold. Valid only when Ingress CLP Hysteresis option is selected. Default Value is 1/2 of max cell count.")


class _BbChanCongstUpdateCode_Type(Integer32):
    """Custom type bbChanCongstUpdateCode based on Integer32"""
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
        *(("dontUpdate", 1),
          ("setCiBit", 2),
          ("setEfciBit", 3),
          ("clearEfciBit", 4))
    )


_BbChanCongstUpdateCode_Type.__name__ = "Integer32"
_BbChanCongstUpdateCode_Object = MibTableColumn
bbChanCongstUpdateCode = _BbChanCongstUpdateCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 24),
    _BbChanCongstUpdateCode_Type()
)
bbChanCongstUpdateCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanCongstUpdateCode.setStatus("current")
if mibBuilder.loadTexts:
    bbChanCongstUpdateCode.setDescription("Ingress Channel Congestion Update Code.")


class _BbChanMaxCellMemThreshold_Type(Integer32):
    """Custom type bbChanMaxCellMemThreshold based on Integer32"""
    defaultValue = 262144

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 512000),
    )


_BbChanMaxCellMemThreshold_Type.__name__ = "Integer32"
_BbChanMaxCellMemThreshold_Object = MibTableColumn
bbChanMaxCellMemThreshold = _BbChanMaxCellMemThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 25),
    _BbChanMaxCellMemThreshold_Type()
)
bbChanMaxCellMemThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanMaxCellMemThreshold.setStatus("current")
if mibBuilder.loadTexts:
    bbChanMaxCellMemThreshold.setDescription("Maximum number of cells of that connection in the memory. Assuming Total Cell Memory is 512K cells, this is defaulted to half of total size.")


class _BbChanIngrPercentUtil_Type(Integer32):
    """Custom type bbChanIngrPercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_BbChanIngrPercentUtil_Type.__name__ = "Integer32"
_BbChanIngrPercentUtil_Object = MibTableColumn
bbChanIngrPercentUtil = _BbChanIngrPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 26),
    _BbChanIngrPercentUtil_Type()
)
bbChanIngrPercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanIngrPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    bbChanIngrPercentUtil.setDescription("Percentage Utilization of the IngrService Rate. This is used for connection admission control.")


class _BbChanEgrPercentUtil_Type(Integer32):
    """Custom type bbChanEgrPercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_BbChanEgrPercentUtil_Type.__name__ = "Integer32"
_BbChanEgrPercentUtil_Object = MibTableColumn
bbChanEgrPercentUtil = _BbChanEgrPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 27),
    _BbChanEgrPercentUtil_Type()
)
bbChanEgrPercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanEgrPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    bbChanEgrPercentUtil.setDescription("Percentage Utilization of the EgrService Rate. This is used for egress bandwidth calculation and connection admission control.")


class _BbChanEgrSrvRate_Type(Integer32):
    """Custom type bbChanEgrSrvRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1412832),
    )


_BbChanEgrSrvRate_Type.__name__ = "Integer32"
_BbChanEgrSrvRate_Object = MibTableColumn
bbChanEgrSrvRate = _BbChanEgrSrvRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 28),
    _BbChanEgrSrvRate_Type()
)
bbChanEgrSrvRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanEgrSrvRate.setStatus("current")
if mibBuilder.loadTexts:
    bbChanEgrSrvRate.setDescription("Egress service rate - This is used for egress bandwidth calculation and for connection admission control. The actual value depends on the speed of the logical interface.")


class _BbChanOvrSubOvrRide_Type(Integer32):
    """Custom type bbChanOvrSubOvrRide based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_BbChanOvrSubOvrRide_Type.__name__ = "Integer32"
_BbChanOvrSubOvrRide_Object = MibTableColumn
bbChanOvrSubOvrRide = _BbChanOvrSubOvrRide_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 29),
    _BbChanOvrSubOvrRide_Type()
)
bbChanOvrSubOvrRide.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanOvrSubOvrRide.setStatus("current")
if mibBuilder.loadTexts:
    bbChanOvrSubOvrRide.setDescription("Channel Over Subscrive Override This MIB variable allows one to add a new connection on a port even if it is over subscribed. ")


class _BbChanLocalVpi_Type(Integer32):
    """Custom type bbChanLocalVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_BbChanLocalVpi_Type.__name__ = "Integer32"
_BbChanLocalVpi_Object = MibTableColumn
bbChanLocalVpi = _BbChanLocalVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 30),
    _BbChanLocalVpi_Type()
)
bbChanLocalVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanLocalVpi.setStatus("current")
if mibBuilder.loadTexts:
    bbChanLocalVpi.setDescription("The VPI value for this channel.")


class _BbChanLocalVci_Type(Integer32):
    """Custom type bbChanLocalVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_BbChanLocalVci_Type.__name__ = "Integer32"
_BbChanLocalVci_Object = MibTableColumn
bbChanLocalVci = _BbChanLocalVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 31),
    _BbChanLocalVci_Type()
)
bbChanLocalVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanLocalVci.setStatus("current")
if mibBuilder.loadTexts:
    bbChanLocalVci.setDescription("The VCI value for this channel.")
_BbChanLocalNsapAddr_Type = IfNsapAddress
_BbChanLocalNsapAddr_Object = MibTableColumn
bbChanLocalNsapAddr = _BbChanLocalNsapAddr_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 32),
    _BbChanLocalNsapAddr_Type()
)
bbChanLocalNsapAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanLocalNsapAddr.setStatus("current")
if mibBuilder.loadTexts:
    bbChanLocalNsapAddr.setDescription("The Near End NSAP Address value for this channel.")


class _BbChanRemoteVpi_Type(Integer32):
    """Custom type bbChanRemoteVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_BbChanRemoteVpi_Type.__name__ = "Integer32"
_BbChanRemoteVpi_Object = MibTableColumn
bbChanRemoteVpi = _BbChanRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 33),
    _BbChanRemoteVpi_Type()
)
bbChanRemoteVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRemoteVpi.setDescription("The VPI value for this channel.")


class _BbChanRemoteVci_Type(Integer32):
    """Custom type bbChanRemoteVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_BbChanRemoteVci_Type.__name__ = "Integer32"
_BbChanRemoteVci_Object = MibTableColumn
bbChanRemoteVci = _BbChanRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 34),
    _BbChanRemoteVci_Type()
)
bbChanRemoteVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRemoteVci.setDescription("The VCI value for this channel.")
_BbChanRemoteNsapAddr_Type = IfNsapAddress
_BbChanRemoteNsapAddr_Object = MibTableColumn
bbChanRemoteNsapAddr = _BbChanRemoteNsapAddr_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 35),
    _BbChanRemoteNsapAddr_Type()
)
bbChanRemoteNsapAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanRemoteNsapAddr.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRemoteNsapAddr.setDescription("The Far End NSAP Address value for this channel.")


class _BbChanMaster_Type(Integer32):
    """Custom type bbChanMaster based on Integer32"""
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


_BbChanMaster_Type.__name__ = "Integer32"
_BbChanMaster_Object = MibTableColumn
bbChanMaster = _BbChanMaster_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 36),
    _BbChanMaster_Type()
)
bbChanMaster.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanMaster.setStatus("current")
if mibBuilder.loadTexts:
    bbChanMaster.setDescription("This is used by the PXM switch platform module, to determine if this endpoint ia master or slave.")


class _BbChanRtePriority_Type(Integer32):
    """Custom type bbChanRtePriority based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_BbChanRtePriority_Type.__name__ = "Integer32"
_BbChanRtePriority_Object = MibTableColumn
bbChanRtePriority = _BbChanRtePriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 37),
    _BbChanRtePriority_Type()
)
bbChanRtePriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanRtePriority.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRtePriority.setDescription("This is also known as class of service, it is used by PXM to determine how important this connection is when selecting connections to route.")


class _BbChanMaxCost_Type(Integer32):
    """Custom type bbChanMaxCost based on Integer32"""
    defaultValue = 255

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_BbChanMaxCost_Type.__name__ = "Integer32"
_BbChanMaxCost_Object = MibTableColumn
bbChanMaxCost = _BbChanMaxCost_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 38),
    _BbChanMaxCost_Type()
)
bbChanMaxCost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanMaxCost.setStatus("current")
if mibBuilder.loadTexts:
    bbChanMaxCost.setDescription("Maximum allowed cost. It is related to Cost Based Routing. This is used by PXM so that it won't choose a path with a cost greater than this configured level.")


class _BbChanRestrictTrkType_Type(Integer32):
    """Custom type bbChanRestrictTrkType based on Integer32"""
    defaultValue = 1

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


_BbChanRestrictTrkType_Type.__name__ = "Integer32"
_BbChanRestrictTrkType_Object = MibTableColumn
bbChanRestrictTrkType = _BbChanRestrictTrkType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 39),
    _BbChanRestrictTrkType_Type()
)
bbChanRestrictTrkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanRestrictTrkType.setStatus("current")
if mibBuilder.loadTexts:
    bbChanRestrictTrkType.setDescription("Restricted trunk type for routind, used by PXM. It specifies that the connection either cannot be routed over satellite trunks or terrestrial trunks, or it can be on any type of trunk.")


class _BbChanTestType_Type(Integer32):
    """Custom type bbChanTestType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("testcon", 1),
          ("testdelay", 2),
          ("notest", 3))
    )


_BbChanTestType_Type.__name__ = "Integer32"
_BbChanTestType_Object = MibTableColumn
bbChanTestType = _BbChanTestType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 40),
    _BbChanTestType_Type()
)
bbChanTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanTestType.setStatus("current")
if mibBuilder.loadTexts:
    bbChanTestType.setDescription("The chanTestType starts testing the continuity or delay of a connection. It sends specific cell patterns toward the network and the terminating end of this connection has to be an AXIS or ASI of a BPX in order for this test to be working. The receiving node would loop back when it receives these cells. The test should be done in about couple of seconds. testcon(1) : The testcon tests the continuity of the connection and testdelay uses the same test except that it measures for delay through the network. To test the delay follow this procedure: a- set chanTestType to testdelay b- read chanTestState till it is Pass or Fail c- Read chanTestResult for the delay if it is Pass * Note that the chanTestType would go back to notest when the test is completed To test the continuity follow this procedure: a- set chanTestType to testcon b- read chanTestState till it is Pass or Fail * Note that the chanTestType would go back to notest when the test is completed You CAN NOT select 2 tests back to back, you have to select one and wait for the result and then start the other one.")


class _BbChanTestState_Type(Integer32):
    """Custom type bbChanTestState based on Integer32"""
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
        *(("passed", 1),
          ("failed", 2),
          ("inprogress", 3),
          ("notinprogress", 4))
    )


_BbChanTestState_Type.__name__ = "Integer32"
_BbChanTestState_Object = MibTableColumn
bbChanTestState = _BbChanTestState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 41),
    _BbChanTestState_Type()
)
bbChanTestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanTestState.setStatus("current")
if mibBuilder.loadTexts:
    bbChanTestState.setDescription("This object provides the state of the test performed on a connection. When you add a connection then the chanTestState becomes notinprogress and when you select any test, it would go to inprogress state and after it completes the test, it will go to failed or passed state. 1 = Passed 2 = Failed 3 = In Progress 4 = Not In Progress ")


class _BbChanTestResult_Type(Integer32):
    """Custom type bbChanTestResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_BbChanTestResult_Type.__name__ = "Integer32"
_BbChanTestResult_Object = MibTableColumn
bbChanTestResult = _BbChanTestResult_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 42),
    _BbChanTestResult_Type()
)
bbChanTestResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanTestResult.setStatus("current")
if mibBuilder.loadTexts:
    bbChanTestResult.setUnits("milliseconds")
if mibBuilder.loadTexts:
    bbChanTestResult.setDescription("This is round trip delay in milliseconds. When you select testdelay option for the chanTestType, the result of the test that is measured in milliseconds can be read in chanTestResult.")


class _BbChanTestTypeCPESide_Type(Integer32):
    """Custom type bbChanTestTypeCPESide based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("testconseg", 1),
          ("notest", 2))
    )


_BbChanTestTypeCPESide_Type.__name__ = "Integer32"
_BbChanTestTypeCPESide_Object = MibTableColumn
bbChanTestTypeCPESide = _BbChanTestTypeCPESide_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 43),
    _BbChanTestTypeCPESide_Type()
)
bbChanTestTypeCPESide.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanTestTypeCPESide.setStatus("current")
if mibBuilder.loadTexts:
    bbChanTestTypeCPESide.setDescription("The chanTestType starts testing the segment continuity of a connection. It sends OAM Segment loopback cell towards port side (CPE) The CPE would loop back the cell To test the continuity follow this procedure: a- set chanTestTypeCPEside to testconseg b- read chanTestState till it is Pass or Fail *Note that the chanTestType would go back to notest when the test is completed.")


class _BbChanTestStateCPESide_Type(Integer32):
    """Custom type bbChanTestStateCPESide based on Integer32"""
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
        *(("passed", 1),
          ("failed", 2),
          ("inprogress", 3),
          ("notinprogress", 4))
    )


_BbChanTestStateCPESide_Type.__name__ = "Integer32"
_BbChanTestStateCPESide_Object = MibTableColumn
bbChanTestStateCPESide = _BbChanTestStateCPESide_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 44),
    _BbChanTestStateCPESide_Type()
)
bbChanTestStateCPESide.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanTestStateCPESide.setStatus("current")
if mibBuilder.loadTexts:
    bbChanTestStateCPESide.setDescription("This shows the state of the test When you add a connection then the chanTestState becomes notinprogress and when you select any test, it would go to inprogress state and after it completes the test, it will go to failed or passed state. 1 = Passed 2 = Failed 3 = In Progress 4 = Not In Progress")


class _BbConnVpcFlag_Type(Integer32):
    """Custom type bbConnVpcFlag based on Integer32"""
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


_BbConnVpcFlag_Type.__name__ = "Integer32"
_BbConnVpcFlag_Object = MibTableColumn
bbConnVpcFlag = _BbConnVpcFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 45),
    _BbConnVpcFlag_Type()
)
bbConnVpcFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbConnVpcFlag.setStatus("current")
if mibBuilder.loadTexts:
    bbConnVpcFlag.setDescription("This represents the connection type, used for PXM to identify VPC/VCC.")


class _BbConnServiceType_Type(Integer32):
    """Custom type bbConnServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              6,
              8)
        )
    )
    namedValues = NamedValues(
        *(("cbr", 1),
          ("vbr", 2),
          ("ubr", 4),
          ("abrstd", 6),
          ("vbrrt", 8))
    )


_BbConnServiceType_Type.__name__ = "Integer32"
_BbConnServiceType_Object = MibTableColumn
bbConnServiceType = _BbConnServiceType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 46),
    _BbConnServiceType_Type()
)
bbConnServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbConnServiceType.setStatus("current")
if mibBuilder.loadTexts:
    bbConnServiceType.setDescription(" This specifies the service type 1 ==> Constant Bit Rate 2 ==> Variable Bit Rate 4 ==> Unspecified Bit Rate 6 ==> Available Bit Rate ( standard ) 8 ==> Variable Bit Rate - Real-Time Note that this is used by PXM card, Also to make it compatible with existing AUSM MIB definition, value 3 is not used. foresight ABR is not supported in PXM , i.e Virtual Service Module ")
_BbConnPCR_Type = Integer32
_BbConnPCR_Object = MibTableColumn
bbConnPCR = _BbConnPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 47),
    _BbConnPCR_Type()
)
bbConnPCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbConnPCR.setStatus("current")
if mibBuilder.loadTexts:
    bbConnPCR.setDescription(" Peak cell rate, could be derived from the end point parameter ")
_BbConnSCR_Type = Integer32
_BbConnSCR_Object = MibTableColumn
bbConnSCR = _BbConnSCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 48),
    _BbConnSCR_Type()
)
bbConnSCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbConnSCR.setStatus("current")
if mibBuilder.loadTexts:
    bbConnSCR.setDescription(" Sustained cell rate, could be derived from the end point parameter ")


class _BbConnPercentUtil_Type(Integer32):
    """Custom type bbConnPercentUtil based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_BbConnPercentUtil_Type.__name__ = "Integer32"
_BbConnPercentUtil_Object = MibTableColumn
bbConnPercentUtil = _BbConnPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 49),
    _BbConnPercentUtil_Type()
)
bbConnPercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbConnPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    bbConnPercentUtil.setDescription(" This is the expected long-term utilization of the channel by this end-point. ")
_BbRemoteConnPCR_Type = Integer32
_BbRemoteConnPCR_Object = MibTableColumn
bbRemoteConnPCR = _BbRemoteConnPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 50),
    _BbRemoteConnPCR_Type()
)
bbRemoteConnPCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbRemoteConnPCR.setStatus("current")
if mibBuilder.loadTexts:
    bbRemoteConnPCR.setDescription(" Peak cell rate of the other end, if not set, will be set to the same as local end PCR (bbChanUpcPCR). However, note that if the PCRs for both local and remote end are set to the different value (i.e., asymmetric conn), then this should be set differently from local end PCR. ")
_BbRemoteConnSCR_Type = Integer32
_BbRemoteConnSCR_Object = MibTableColumn
bbRemoteConnSCR = _BbRemoteConnSCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 51),
    _BbRemoteConnSCR_Type()
)
bbRemoteConnSCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbRemoteConnSCR.setStatus("current")
if mibBuilder.loadTexts:
    bbRemoteConnSCR.setDescription(" Sustained cell rate of the other end, if not set, will be set to the same as local end SCR (bbChanUpcSCR). However, note that if the PCRs for both local and remote end are set to the different value (i.e., asymmetric conn), then this should be set differently from local end SCR. ")


class _BbRemoteConnPercentUtil_Type(Integer32):
    """Custom type bbRemoteConnPercentUtil based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_BbRemoteConnPercentUtil_Type.__name__ = "Integer32"
_BbRemoteConnPercentUtil_Object = MibTableColumn
bbRemoteConnPercentUtil = _BbRemoteConnPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 52),
    _BbRemoteConnPercentUtil_Type()
)
bbRemoteConnPercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbRemoteConnPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    bbRemoteConnPercentUtil.setDescription(" This is the expected long-term utilization of the channel by this end-point. If this is not specified in the connection setup request, it'll be defaulted to 100 percent ")


class _BbChanUpcMCR_Type(Integer32):
    """Custom type bbChanUpcMCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1412832),
    )


_BbChanUpcMCR_Type.__name__ = "Integer32"
_BbChanUpcMCR_Object = MibTableColumn
bbChanUpcMCR = _BbChanUpcMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 1, 1, 53),
    _BbChanUpcMCR_Type()
)
bbChanUpcMCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    bbChanUpcMCR.setStatus("current")
if mibBuilder.loadTexts:
    bbChanUpcMCR.setDescription(" SCR, Sustainable Cell Rate, is an upper bound on the conforming average rate of an ATM connection, over time scales which are long relative to those for which the PCR is defined. Enforcement of this bound by the UPC could allow the network to allocate sufficient resources, but less than thos based on the PCR, and still ensure that the performance objectives (e.g., Cell Loss Ratio) can be achieved. . Units: cell per second. . Applicable connection types: . ABR . Ranges: T3 : 50-96000 E3 : 50-80000 OC3 : 50-353208 OC12: 50-1412832 . Default: 50 ")


class _BbChanNumNextAvailable_Type(Integer32):
    """Custom type bbChanNumNextAvailable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4111),
    )


_BbChanNumNextAvailable_Type.__name__ = "Integer32"
_BbChanNumNextAvailable_Object = MibScalar
bbChanNumNextAvailable = _BbChanNumNextAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 2),
    _BbChanNumNextAvailable_Type()
)
bbChanNumNextAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanNumNextAvailable.setStatus("current")
if mibBuilder.loadTexts:
    bbChanNumNextAvailable.setDescription(" This variable contains the next unused channel number of the possible 4096 . This number can be used in channel config table. ChanNumNextAvailable gets updated whenever this number is used to create a new logical channel. Value 0 for this variable indicates that no more channels are available. ")


class _BbChanVpIdNextAvailable_Type(Integer32):
    """Custom type bbChanVpIdNextAvailable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_BbChanVpIdNextAvailable_Type.__name__ = "Integer32"
_BbChanVpIdNextAvailable_Object = MibScalar
bbChanVpIdNextAvailable = _BbChanVpIdNextAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 1, 3),
    _BbChanVpIdNextAvailable_Type()
)
bbChanVpIdNextAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanVpIdNextAvailable.setStatus("current")
if mibBuilder.loadTexts:
    bbChanVpIdNextAvailable.setDescription(" This in only valid for a Service Module, will NOT be used in PXM. This variable contains the next unused local VPId of the possible 1 to 4095. This number can be used in channel config table. It gets updated if the number is used to create a new vp connection. The max. no. of VP conn.s is limited to the VPI range configured for this logical interface. Value of 0 for this variable indicates that no more vp connections are available ")
_BbChanStateGrpTable_Object = MibTable
bbChanStateGrpTable = _BbChanStateGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 2, 1)
)
if mibBuilder.loadTexts:
    bbChanStateGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    bbChanStateGrpTable.setDescription(" The Broadband Channel state table is for a channel on logical interface. There will an entry for each of the channel added on the logical partition of the physical line. ")
_BbChanStateGrpEntry_Object = MibTableRow
bbChanStateGrpEntry = _BbChanStateGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 2, 1, 1)
)
bbChanStateGrpEntry.setIndexNames(
    (0, "CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanStateNum"),
)
if mibBuilder.loadTexts:
    bbChanStateGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    bbChanStateGrpEntry.setDescription(" The state table is for logical channel. The available number of channels on the broadband interface (user ports) on the PXM card is restricted to 4K. The PXM card has 2 Queue Engines ( QE0 and QE1). Current calculations allow 31954 GLCNs on QE0, and 31748 GLCNs on QE1. ")


class _BbChanStateNum_Type(Integer32):
    """Custom type bbChanStateNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4111),
    )


_BbChanStateNum_Type.__name__ = "Integer32"
_BbChanStateNum_Object = MibTableColumn
bbChanStateNum = _BbChanStateNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 2, 1, 1, 1),
    _BbChanStateNum_Type()
)
bbChanStateNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanStateNum.setStatus("current")
if mibBuilder.loadTexts:
    bbChanStateNum.setDescription("Refers to the logical channel number.")


class _BbChanState_Type(Integer32):
    """Custom type bbChanState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notconfigured", 1),
          ("normal", 2),
          ("alarm", 3))
    )


_BbChanState_Type.__name__ = "Integer32"
_BbChanState_Object = MibTableColumn
bbChanState = _BbChanState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 2, 1, 1, 2),
    _BbChanState_Type()
)
bbChanState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanState.setStatus("current")
if mibBuilder.loadTexts:
    bbChanState.setDescription("This variable indicates the state of the VC (channel).")


class _BbChanEgrXmtState_Type(Integer32):
    """Custom type bbChanEgrXmtState based on Integer32"""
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
          ("normal", 2),
          ("sendingAis", 3),
          ("sendingFerf", 4))
    )


_BbChanEgrXmtState_Type.__name__ = "Integer32"
_BbChanEgrXmtState_Object = MibTableColumn
bbChanEgrXmtState = _BbChanEgrXmtState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 2, 1, 1, 3),
    _BbChanEgrXmtState_Type()
)
bbChanEgrXmtState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanEgrXmtState.setStatus("current")
if mibBuilder.loadTexts:
    bbChanEgrXmtState.setDescription("Indicates the status of port transmit(Egress).")


class _BbChanIngrRcvState_Type(Integer32):
    """Custom type bbChanIngrRcvState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("normal", 2),
          ("receivingAis", 3),
          ("receivingFerf", 4),
          ("alarm", 5))
    )


_BbChanIngrRcvState_Type.__name__ = "Integer32"
_BbChanIngrRcvState_Object = MibTableColumn
bbChanIngrRcvState = _BbChanIngrRcvState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 2, 7, 2, 1, 1, 4),
    _BbChanIngrRcvState_Type()
)
bbChanIngrRcvState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bbChanIngrRcvState.setStatus("current")
if mibBuilder.loadTexts:
    bbChanIngrRcvState.setDescription("indicates the status of port receive(Ingress).")
_CwbAtmConnMIBConformance_ObjectIdentity = ObjectIdentity
cwbAtmConnMIBConformance = _CwbAtmConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2)
)
_CwbAtmConnMIBGroups_ObjectIdentity = ObjectIdentity
cwbAtmConnMIBGroups = _CwbAtmConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2, 1)
)
_CwbAtmConnMIBCompliances_ObjectIdentity = ObjectIdentity
cwbAtmConnMIBCompliances = _CwbAtmConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2, 2)
)

# Managed Objects groups

cwbAtmConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2, 1, 1)
)
cwbAtmConnGroup.setObjects(
      *(("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanCnfNum"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanRowStatus"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanConnType"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanServiceType"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanConnDesc"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanSvcFlag"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanSvcConnId"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanIfNum"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanVpi"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanVci"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcEnable"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcPCR"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcCDVT"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcSCR"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcMBS"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanGcra1Action"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanGcra2Action"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcSCRPolicing"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanEfciThreshold"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanDiscardOption"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanFrmDiscardThreshold"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanClpHiThreshold"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanClpLoThreshold"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanCongstUpdateCode"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanMaxCellMemThreshold"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanIngrPercentUtil"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanEgrPercentUtil"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanEgrSrvRate"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanOvrSubOvrRide"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanLocalVpi"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanLocalVci"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanLocalNsapAddr"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanRemoteVpi"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanRemoteVci"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanRemoteNsapAddr"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanMaster"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanRtePriority"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanMaxCost"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanRestrictTrkType"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanTestType"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanTestState"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanTestResult"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanTestTypeCPESide"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanTestStateCPESide"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbConnVpcFlag"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbConnServiceType"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbConnPCR"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbConnSCR"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbConnPercentUtil"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbRemoteConnPCR"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbRemoteConnSCR"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbRemoteConnPercentUtil"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanUpcMCR"))
)
if mibBuilder.loadTexts:
    cwbAtmConnGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwbAtmConnGroup.setDescription("A collection of objects providing information applicable to an ATM Connection on broad band interfaces.")

cwbAtmConnStateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2, 1, 2)
)
cwbAtmConnStateGroup.setObjects(
      *(("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanStateNum"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanState"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanEgrXmtState"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanIngrRcvState"))
)
if mibBuilder.loadTexts:
    cwbAtmConnStateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwbAtmConnStateGroup.setDescription("A collection of objects related to state of ATM Connections on Broad band interface.")

cwbAtmConnGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2, 1, 3)
)
cwbAtmConnGeneralGroup.setObjects(
      *(("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanNumNextAvailable"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "bbChanVpIdNextAvailable"))
)
if mibBuilder.loadTexts:
    cwbAtmConnGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwbAtmConnGeneralGroup.setDescription("A collection of objects related to next available channeli number and next available VPI value of connections supported.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwbAtmConnCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 35, 2, 2, 1)
)
cwbAtmConnCompliance.setObjects(
      *(("CISCO-WAN-BBIF-ATM-CONN-MIB", "cwbAtmConnGroup"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "cwbAtmConnStateGroup"),
        ("CISCO-WAN-BBIF-ATM-CONN-MIB", "cwbAtmConnGeneralGroup"))
)
if mibBuilder.loadTexts:
    cwbAtmConnCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwbAtmConnCompliance.setDescription("The compliance statement for SNMP entities which support Frame realy connection MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-BBIF-ATM-CONN-MIB",
    **{"IfNsapAddress": IfNsapAddress,
       "bbChanCnfGrpTable": bbChanCnfGrpTable,
       "bbChanCnfGrpEntry": bbChanCnfGrpEntry,
       "bbChanCnfNum": bbChanCnfNum,
       "bbChanRowStatus": bbChanRowStatus,
       "bbChanConnType": bbChanConnType,
       "bbChanServiceType": bbChanServiceType,
       "bbChanConnDesc": bbChanConnDesc,
       "bbChanSvcFlag": bbChanSvcFlag,
       "bbChanSvcConnId": bbChanSvcConnId,
       "bbChanIfNum": bbChanIfNum,
       "bbChanVpi": bbChanVpi,
       "bbChanVci": bbChanVci,
       "bbChanUpcEnable": bbChanUpcEnable,
       "bbChanUpcPCR": bbChanUpcPCR,
       "bbChanUpcCDVT": bbChanUpcCDVT,
       "bbChanUpcSCR": bbChanUpcSCR,
       "bbChanUpcMBS": bbChanUpcMBS,
       "bbChanGcra1Action": bbChanGcra1Action,
       "bbChanGcra2Action": bbChanGcra2Action,
       "bbChanUpcSCRPolicing": bbChanUpcSCRPolicing,
       "bbChanEfciThreshold": bbChanEfciThreshold,
       "bbChanDiscardOption": bbChanDiscardOption,
       "bbChanFrmDiscardThreshold": bbChanFrmDiscardThreshold,
       "bbChanClpHiThreshold": bbChanClpHiThreshold,
       "bbChanClpLoThreshold": bbChanClpLoThreshold,
       "bbChanCongstUpdateCode": bbChanCongstUpdateCode,
       "bbChanMaxCellMemThreshold": bbChanMaxCellMemThreshold,
       "bbChanIngrPercentUtil": bbChanIngrPercentUtil,
       "bbChanEgrPercentUtil": bbChanEgrPercentUtil,
       "bbChanEgrSrvRate": bbChanEgrSrvRate,
       "bbChanOvrSubOvrRide": bbChanOvrSubOvrRide,
       "bbChanLocalVpi": bbChanLocalVpi,
       "bbChanLocalVci": bbChanLocalVci,
       "bbChanLocalNsapAddr": bbChanLocalNsapAddr,
       "bbChanRemoteVpi": bbChanRemoteVpi,
       "bbChanRemoteVci": bbChanRemoteVci,
       "bbChanRemoteNsapAddr": bbChanRemoteNsapAddr,
       "bbChanMaster": bbChanMaster,
       "bbChanRtePriority": bbChanRtePriority,
       "bbChanMaxCost": bbChanMaxCost,
       "bbChanRestrictTrkType": bbChanRestrictTrkType,
       "bbChanTestType": bbChanTestType,
       "bbChanTestState": bbChanTestState,
       "bbChanTestResult": bbChanTestResult,
       "bbChanTestTypeCPESide": bbChanTestTypeCPESide,
       "bbChanTestStateCPESide": bbChanTestStateCPESide,
       "bbConnVpcFlag": bbConnVpcFlag,
       "bbConnServiceType": bbConnServiceType,
       "bbConnPCR": bbConnPCR,
       "bbConnSCR": bbConnSCR,
       "bbConnPercentUtil": bbConnPercentUtil,
       "bbRemoteConnPCR": bbRemoteConnPCR,
       "bbRemoteConnSCR": bbRemoteConnSCR,
       "bbRemoteConnPercentUtil": bbRemoteConnPercentUtil,
       "bbChanUpcMCR": bbChanUpcMCR,
       "bbChanNumNextAvailable": bbChanNumNextAvailable,
       "bbChanVpIdNextAvailable": bbChanVpIdNextAvailable,
       "bbChanStateGrpTable": bbChanStateGrpTable,
       "bbChanStateGrpEntry": bbChanStateGrpEntry,
       "bbChanStateNum": bbChanStateNum,
       "bbChanState": bbChanState,
       "bbChanEgrXmtState": bbChanEgrXmtState,
       "bbChanIngrRcvState": bbChanIngrRcvState,
       "ciscoWanBbifAtmConnMIB": ciscoWanBbifAtmConnMIB,
       "cwbAtmConnMIBConformance": cwbAtmConnMIBConformance,
       "cwbAtmConnMIBGroups": cwbAtmConnMIBGroups,
       "cwbAtmConnGroup": cwbAtmConnGroup,
       "cwbAtmConnStateGroup": cwbAtmConnStateGroup,
       "cwbAtmConnGeneralGroup": cwbAtmConnGeneralGroup,
       "cwbAtmConnMIBCompliances": cwbAtmConnMIBCompliances,
       "cwbAtmConnCompliance": cwbAtmConnCompliance}
)

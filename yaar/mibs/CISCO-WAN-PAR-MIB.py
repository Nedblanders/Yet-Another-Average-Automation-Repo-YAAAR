# SNMP MIB module (CISCO-WAN-PAR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-PAR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:12 2026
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

(par,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "par")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoWanParMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 63)
)
if mibBuilder.loadTexts:
    ciscoWanParMIB.setRevisions(
        ("2002-09-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanParMIB.setLastUpdated("200209100000Z")
if mibBuilder.loadTexts:
    ciscoWanParMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanParMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanParMIB.setDescription("The MIB module for configuring AutoRoute controller. The Portable AutoRoute(PAR) is a Controller providing routing capabilities in Network of Cisco MGX and BPX Switches. PAR controller performs following functions: - Connection Provisioning. Adding/Deleting/modifying connections - Connection Alarm Management. On receipt of a failure event, PAR sends messages to condition the connection. - Annex G functionality. Manages the LMI communication between feeder and routing node. - Clocking Control. PAR handles the clocking selection for the switch.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_ParSelfNode_ObjectIdentity = ObjectIdentity
parSelfNode = _ParSelfNode_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 1)
)


class _ParSnNodeId_Type(Integer32):
    """Custom type parSnNodeId based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 223),
    )


_ParSnNodeId_Type.__name__ = "Integer32"
_ParSnNodeId_Object = MibScalar
parSnNodeId = _ParSnNodeId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 1, 1),
    _ParSnNodeId_Type()
)
parSnNodeId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSnNodeId.setStatus("current")
if mibBuilder.loadTexts:
    parSnNodeId.setDescription(" This object specifies the node number of the node. When the network manager tries to modify the value of this object, a message is sent node state machine which propagates this information and the value gets modified only if the new node number is successfully propagated. The node number uniquely identifies a routing node in a network.")
_ParSnNodeIP_Type = IpAddress
_ParSnNodeIP_Object = MibScalar
parSnNodeIP = _ParSnNodeIP_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 1, 2),
    _ParSnNodeIP_Type()
)
parSnNodeIP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSnNodeIP.setStatus("current")
if mibBuilder.loadTexts:
    parSnNodeIP.setDescription("This object specifies the IP address for routing node and is used for communication with SNMP manager(for example Cisco Wan Manager:CWM).")


class _ParSnNodeName_Type(DisplayString):
    """Custom type parSnNodeName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )


_ParSnNodeName_Type.__name__ = "DisplayString"
_ParSnNodeName_Object = MibScalar
parSnNodeName = _ParSnNodeName_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 1, 3),
    _ParSnNodeName_Type()
)
parSnNodeName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSnNodeName.setStatus("current")
if mibBuilder.loadTexts:
    parSnNodeName.setDescription("This object specifies the name of the node and is unique among all the nodes in the network. Whenever the name of the node is changed, AutoRoute has to propagate the information to the other nodes in the network. It also specifies the name of a PAR Feeder node.")
_ParSnRevision_Type = DisplayString
_ParSnRevision_Object = MibScalar
parSnRevision = _ParSnRevision_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 1, 4),
    _ParSnRevision_Type()
)
parSnRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSnRevision.setStatus("current")
if mibBuilder.loadTexts:
    parSnRevision.setDescription("This object specifies the primary revision of the PAR running on the node. Format: cc.c.cc Where: c = one ascii character")


class _ParSnNodeAlarmStatus_Type(Integer32):
    """Custom type parSnNodeAlarmStatus based on Integer32"""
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
        *(("clear", 1),
          ("minor", 2),
          ("major", 3),
          ("unreach", 4))
    )


_ParSnNodeAlarmStatus_Type.__name__ = "Integer32"
_ParSnNodeAlarmStatus_Object = MibScalar
parSnNodeAlarmStatus = _ParSnNodeAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 1, 5),
    _ParSnNodeAlarmStatus_Type()
)
parSnNodeAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSnNodeAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    parSnNodeAlarmStatus.setDescription("This object specifies the type of alarm on the node. clear(1) : No Alarm minor(2) : Minor Alarm major(3) : Major Alarm unreach(4) : Node is unreachable.")


class _ParSnNumberOfTrunks_Type(Integer32):
    """Custom type parSnNumberOfTrunks based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_ParSnNumberOfTrunks_Type.__name__ = "Integer32"
_ParSnNumberOfTrunks_Object = MibScalar
parSnNumberOfTrunks = _ParSnNumberOfTrunks_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 1, 6),
    _ParSnNumberOfTrunks_Type()
)
parSnNumberOfTrunks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSnNumberOfTrunks.setStatus("current")
if mibBuilder.loadTexts:
    parSnNumberOfTrunks.setDescription("This object specifies the number of trunks attached to the node.")
_ParInterfaces_ObjectIdentity = ObjectIdentity
parInterfaces = _ParInterfaces_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 2)
)
_ParIfTable_Object = MibTable
parIfTable = _ParIfTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1)
)
if mibBuilder.loadTexts:
    parIfTable.setStatus("current")
if mibBuilder.loadTexts:
    parIfTable.setDescription("Table of all logical interfaces supported by PAR")
_ParIfEntry_Object = MibTableRow
parIfEntry = _ParIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1)
)
parIfEntry.setIndexNames(
    (0, "CISCO-WAN-PAR-MIB", "parIfLogicalInterface"),
)
if mibBuilder.loadTexts:
    parIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    parIfEntry.setDescription("Entries for logical interfaces.")


class _ParIfLogicalInterface_Type(Integer32):
    """Custom type parIfLogicalInterface based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ParIfLogicalInterface_Type.__name__ = "Integer32"
_ParIfLogicalInterface_Object = MibTableColumn
parIfLogicalInterface = _ParIfLogicalInterface_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 1),
    _ParIfLogicalInterface_Type()
)
parIfLogicalInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfLogicalInterface.setStatus("current")
if mibBuilder.loadTexts:
    parIfLogicalInterface.setDescription("This object specifies the logical interface number.")


class _ParIfType_Type(Integer32):
    """Custom type parIfType based on Integer32"""
    defaultValue = 1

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
        *(("userport", 1),
          ("routingtrunk", 2),
          ("feedertrunk", 3),
          ("clkport", 4),
          ("virtualtrunk", 5))
    )


_ParIfType_Type.__name__ = "Integer32"
_ParIfType_Object = MibTableColumn
parIfType = _ParIfType_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 2),
    _ParIfType_Type()
)
parIfType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parIfType.setStatus("current")
if mibBuilder.loadTexts:
    parIfType.setDescription("This object specifies the type of interface. User ports need to be UNI interface. The trunks can be either UNI or NNI. userport(1) : UNI interface. This is for user ports. routingtrunk(2) : NNI interface. This value can be set provided there are no connections on the interface. feedertrunk(3) : It is feeder trunk. clkport(4) : Clock port. virtualtrunk(5): Virtual Trunk. Type of interface can be changed from nni(2) to uni(1) if the trunk is not added.")


class _ParIfOperStatus_Type(Integer32):
    """Custom type parIfOperStatus based on Integer32"""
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
        *(("up", 1),
          ("added", 2),
          ("failed", 3),
          ("added-failed", 4))
    )


_ParIfOperStatus_Type.__name__ = "Integer32"
_ParIfOperStatus_Object = MibTableColumn
parIfOperStatus = _ParIfOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 3),
    _ParIfOperStatus_Type()
)
parIfOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    parIfOperStatus.setDescription("This object specifies the operation status of the interface. up(1) : Interface is up. This value is applicable for UNI as well as NNI interfaces. added(2) : Interface is added. This value is applicable for NNI interfaces. failed(3) : Interface is failed. This value is applicable for UNI as well as NNI interfaces. added-failed (4) : Interface is failed. This value is applicable for NNI interfaces. interfaces.")
_ParIfTxBw_Type = Integer32
_ParIfTxBw_Object = MibTableColumn
parIfTxBw = _ParIfTxBw_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 4),
    _ParIfTxBw_Type()
)
parIfTxBw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfTxBw.setStatus("current")
if mibBuilder.loadTexts:
    parIfTxBw.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    parIfTxBw.setDescription("This object specifies the transmit bandwidth for the interface.")
_ParIfRxBw_Type = Integer32
_ParIfRxBw_Object = MibTableColumn
parIfRxBw = _ParIfRxBw_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 5),
    _ParIfRxBw_Type()
)
parIfRxBw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfRxBw.setStatus("current")
if mibBuilder.loadTexts:
    parIfRxBw.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    parIfRxBw.setDescription("This object specifies the receive bandwidth for the interface.")
_ParIfMaxConn_Type = Integer32
_ParIfMaxConn_Object = MibTableColumn
parIfMaxConn = _ParIfMaxConn_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 6),
    _ParIfMaxConn_Type()
)
parIfMaxConn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfMaxConn.setStatus("current")
if mibBuilder.loadTexts:
    parIfMaxConn.setDescription("This object specifies the maximum number of connections that can be configured over the interface.")
_ParIfHiAddrMin_Type = Integer32
_ParIfHiAddrMin_Object = MibTableColumn
parIfHiAddrMin = _ParIfHiAddrMin_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 7),
    _ParIfHiAddrMin_Type()
)
parIfHiAddrMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfHiAddrMin.setStatus("current")
if mibBuilder.loadTexts:
    parIfHiAddrMin.setDescription("This object specifies the minimum VPI that PAR can use for configuring connection in the interface.")
_ParIfHiAddrMax_Type = Integer32
_ParIfHiAddrMax_Object = MibTableColumn
parIfHiAddrMax = _ParIfHiAddrMax_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 8),
    _ParIfHiAddrMax_Type()
)
parIfHiAddrMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfHiAddrMax.setStatus("current")
if mibBuilder.loadTexts:
    parIfHiAddrMax.setDescription("This object specifies the maximum VPI that PAR can use for configuring connection in the interface.")
_ParIfLoAddrMin_Type = Integer32
_ParIfLoAddrMin_Object = MibTableColumn
parIfLoAddrMin = _ParIfLoAddrMin_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 9),
    _ParIfLoAddrMin_Type()
)
parIfLoAddrMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfLoAddrMin.setStatus("current")
if mibBuilder.loadTexts:
    parIfLoAddrMin.setDescription("This object specifies the minimum VCI that PAR can use for configuring connection in the interface.")
_ParIfLoAddrMax_Type = Integer32
_ParIfLoAddrMax_Object = MibTableColumn
parIfLoAddrMax = _ParIfLoAddrMax_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 1, 1, 10),
    _ParIfLoAddrMax_Type()
)
parIfLoAddrMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parIfLoAddrMax.setStatus("current")
if mibBuilder.loadTexts:
    parIfLoAddrMax.setDescription("This object specifies the maximum VCI that PAR can use for configuring connection in the interface.")
_ParTrkTable_Object = MibTable
parTrkTable = _ParTrkTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2)
)
if mibBuilder.loadTexts:
    parTrkTable.setStatus("current")
if mibBuilder.loadTexts:
    parTrkTable.setDescription("The table containing trunk parameters.")
_ParTrkEntry_Object = MibTableRow
parTrkEntry = _ParTrkEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1)
)
parTrkEntry.setIndexNames(
    (0, "CISCO-WAN-PAR-MIB", "parIfLogicalInterface"),
)
if mibBuilder.loadTexts:
    parTrkEntry.setStatus("current")
if mibBuilder.loadTexts:
    parTrkEntry.setDescription("Entries for logical interfaces configured as trunks (parIfType nni).")
_ParTrkId_Type = Integer32
_ParTrkId_Object = MibTableColumn
parTrkId = _ParTrkId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 1),
    _ParTrkId_Type()
)
parTrkId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkId.setStatus("current")
if mibBuilder.loadTexts:
    parTrkId.setDescription("This object specifies the logical trunk number associated with the trunk at the local node.")


class _ParTrkStatReserve_Type(Integer32):
    """Custom type parTrkStatReserve based on Integer32"""
    defaultValue = 1000


_ParTrkStatReserve_Type.__name__ = "Integer32"
_ParTrkStatReserve_Object = MibTableColumn
parTrkStatReserve = _ParTrkStatReserve_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 2),
    _ParTrkStatReserve_Type()
)
parTrkStatReserve.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkStatReserve.setStatus("current")
if mibBuilder.loadTexts:
    parTrkStatReserve.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    parTrkStatReserve.setDescription("Specifies the bandwidth reserved as Statistical Reserve on the trunk in units of cells per second. This object cannot take a value beyond the bandwidth capacity of the trunk.")


class _ParTrkCnfgCcRestrict_Type(TruthValue):
    """Custom type parTrkCnfgCcRestrict based on TruthValue"""
    defaultValue = 2


_ParTrkCnfgCcRestrict_Type.__name__ = "TruthValue"
_ParTrkCnfgCcRestrict_Object = MibTableColumn
parTrkCnfgCcRestrict = _ParTrkCnfgCcRestrict_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 3),
    _ParTrkCnfgCcRestrict_Type()
)
parTrkCnfgCcRestrict.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgCcRestrict.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgCcRestrict.setDescription("This object specifies the operators preference for routing control plane traffic on the interface. If the object is set to False, then the interface may be chosen for control plane traffic. If it is True, then the interface is not chosen, unless there is no other trunk with parIfOperStatus added(2), in which case it is chosen regardless of the value of this object.")


class _ParTrkCnfgLineType_Type(Integer32):
    """Custom type parTrkCnfgLineType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("terrestrial", 1),
          ("satellite", 2))
    )


_ParTrkCnfgLineType_Type.__name__ = "Integer32"
_ParTrkCnfgLineType_Object = MibTableColumn
parTrkCnfgLineType = _ParTrkCnfgLineType_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 4),
    _ParTrkCnfgLineType_Type()
)
parTrkCnfgLineType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgLineType.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgLineType.setDescription("This object specifies the type of interface terrestrial or satellite. The interfaces configured as terrestrial(1) are preferred over those configured as satellite(2) for routing control plane traffic. This information is also used for connections for which routing restrictions are specified.")


class _ParTrkCnfgPassSync_Type(TruthValue):
    """Custom type parTrkCnfgPassSync based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgPassSync_Type.__name__ = "TruthValue"
_ParTrkCnfgPassSync_Object = MibTableColumn
parTrkCnfgPassSync = _ParTrkCnfgPassSync_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 5),
    _ParTrkCnfgPassSync_Type()
)
parTrkCnfgPassSync.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgPassSync.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgPassSync.setDescription("This object specifies whether the trunk can be used to pass clock sync. If the value of this object is True, clock can be synchronized through the trunk; otherwise not.")


class _ParTrkCnfgDerouteDelay_Type(Integer32):
    """Custom type parTrkCnfgDerouteDelay based on Integer32"""
    defaultValue = 0


_ParTrkCnfgDerouteDelay_Type.__name__ = "Integer32"
_ParTrkCnfgDerouteDelay_Object = MibTableColumn
parTrkCnfgDerouteDelay = _ParTrkCnfgDerouteDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 6),
    _ParTrkCnfgDerouteDelay_Type()
)
parTrkCnfgDerouteDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgDerouteDelay.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgDerouteDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    parTrkCnfgDerouteDelay.setDescription("This object specifies the value of deroute delay timer in seconds.")


class _ParTrkCnfgTrafficClassFst_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassFst based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassFst_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassFst_Object = MibTableColumn
parTrkCnfgTrafficClassFst = _ParTrkCnfgTrafficClassFst_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 7),
    _ParTrkCnfgTrafficClassFst_Type()
)
parTrkCnfgTrafficClassFst.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassFst.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassFst.setDescription("This object indicates whether Foresight traffic can be routed over the trunk. If the value is true(1), it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassFr_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassFr based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassFr_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassFr_Object = MibTableColumn
parTrkCnfgTrafficClassFr = _ParTrkCnfgTrafficClassFr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 8),
    _ParTrkCnfgTrafficClassFr_Type()
)
parTrkCnfgTrafficClassFr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassFr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassFr.setDescription("This object indicates whether Frame Relay traffic can be routed over the trunk. If the value is true(1), it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassNts_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassNts based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassNts_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassNts_Object = MibTableColumn
parTrkCnfgTrafficClassNts = _ParTrkCnfgTrafficClassNts_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 9),
    _ParTrkCnfgTrafficClassNts_Type()
)
parTrkCnfgTrafficClassNts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassNts.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassNts.setDescription("This object indicates whether Non-Time Stamped traffic can be routed over the trunk. If the value is true(1) it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassTs_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassTs based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassTs_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassTs_Object = MibTableColumn
parTrkCnfgTrafficClassTs = _ParTrkCnfgTrafficClassTs_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 10),
    _ParTrkCnfgTrafficClassTs_Type()
)
parTrkCnfgTrafficClassTs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassTs.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassTs.setDescription("This object indicates whether Time Stamped traffic can be routed over the trunk. If the value is true(1) it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassVoice_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassVoice based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassVoice_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassVoice_Object = MibTableColumn
parTrkCnfgTrafficClassVoice = _ParTrkCnfgTrafficClassVoice_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 11),
    _ParTrkCnfgTrafficClassVoice_Type()
)
parTrkCnfgTrafficClassVoice.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassVoice.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassVoice.setDescription("This object indicates whether Voice traffic can be routed over the trunk. If the value is true(1), it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassCbr_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassCbr based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassCbr_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassCbr_Object = MibTableColumn
parTrkCnfgTrafficClassCbr = _ParTrkCnfgTrafficClassCbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 12),
    _ParTrkCnfgTrafficClassCbr_Type()
)
parTrkCnfgTrafficClassCbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassCbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassCbr.setDescription("This object indicates whether Constant Bit Rate traffic can be routed over the trunk. If the value is true(1), it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassVbr_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassVbr based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassVbr_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassVbr_Object = MibTableColumn
parTrkCnfgTrafficClassVbr = _ParTrkCnfgTrafficClassVbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 13),
    _ParTrkCnfgTrafficClassVbr_Type()
)
parTrkCnfgTrafficClassVbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassVbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassVbr.setDescription("This object indicates whether Variable Bit Rate traffic can be routed over the trunk. If the value is true(1), it can be rerouted otherwise not.")


class _ParTrkCnfgTrafficClassAbr_Type(TruthValue):
    """Custom type parTrkCnfgTrafficClassAbr based on TruthValue"""
    defaultValue = 1


_ParTrkCnfgTrafficClassAbr_Type.__name__ = "TruthValue"
_ParTrkCnfgTrafficClassAbr_Object = MibTableColumn
parTrkCnfgTrafficClassAbr = _ParTrkCnfgTrafficClassAbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 14),
    _ParTrkCnfgTrafficClassAbr_Type()
)
parTrkCnfgTrafficClassAbr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassAbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgTrafficClassAbr.setDescription("This object indicates whether Available Bit Rate traffic can be routed over the trunk. If the value is true(1), it can be rerouted otherwise not.")


class _ParTrkCnfgAdminStatus_Type(Integer32):
    """Custom type parTrkCnfgAdminStatus based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("delete", 2))
    )


_ParTrkCnfgAdminStatus_Type.__name__ = "Integer32"
_ParTrkCnfgAdminStatus_Object = MibTableColumn
parTrkCnfgAdminStatus = _ParTrkCnfgAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 15),
    _ParTrkCnfgAdminStatus_Type()
)
parTrkCnfgAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgAdminStatus.setDescription("This object can be used to add or delete the trunk. The value of this object can be set to add(1) only if the parIfOperStatus is up(1). The value can be set to delete if parIfOperStatus is added or added-failed")


class _ParTrkCnfgRoutingCost_Type(Integer32):
    """Custom type parTrkCnfgRoutingCost based on Integer32"""
    defaultValue = 7

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_ParTrkCnfgRoutingCost_Type.__name__ = "Integer32"
_ParTrkCnfgRoutingCost_Object = MibTableColumn
parTrkCnfgRoutingCost = _ParTrkCnfgRoutingCost_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 16),
    _ParTrkCnfgRoutingCost_Type()
)
parTrkCnfgRoutingCost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgRoutingCost.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgRoutingCost.setDescription("This object specifies the cost associated with the trunk for the purpose of routing the connections. This object has significance if cost based routing feature is enabled(parCmParmsCostBased)")
_ParTrkCnfgVccConids_Type = Integer32
_ParTrkCnfgVccConids_Object = MibTableColumn
parTrkCnfgVccConids = _ParTrkCnfgVccConids_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 17),
    _ParTrkCnfgVccConids_Type()
)
parTrkCnfgVccConids.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgVccConids.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgVccConids.setDescription("The maximum number of routing resource available on the trunk for VCC connections.")
_ParTrkCnfgVpcConids_Type = Integer32
_ParTrkCnfgVpcConids_Object = MibTableColumn
parTrkCnfgVpcConids = _ParTrkCnfgVpcConids_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 18),
    _ParTrkCnfgVpcConids_Type()
)
parTrkCnfgVpcConids.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parTrkCnfgVpcConids.setStatus("current")
if mibBuilder.loadTexts:
    parTrkCnfgVpcConids.setDescription("The maximum number of routing resource available on the trunk for VPC connections")


class _ParTrkLocalSlotNumber_Type(Integer32):
    """Custom type parTrkLocalSlotNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_ParTrkLocalSlotNumber_Type.__name__ = "Integer32"
_ParTrkLocalSlotNumber_Object = MibTableColumn
parTrkLocalSlotNumber = _ParTrkLocalSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 19),
    _ParTrkLocalSlotNumber_Type()
)
parTrkLocalSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLocalSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLocalSlotNumber.setDescription("This object specifies the slot number of the interface card associated with the trunk at the local node.")


class _ParTrkLocalPortNumber_Type(Integer32):
    """Custom type parTrkLocalPortNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ParTrkLocalPortNumber_Type.__name__ = "Integer32"
_ParTrkLocalPortNumber_Object = MibTableColumn
parTrkLocalPortNumber = _ParTrkLocalPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 20),
    _ParTrkLocalPortNumber_Type()
)
parTrkLocalPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLocalPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLocalPortNumber.setDescription("This object specifies the port number of the interface card associated with the trunk at the local node.")


class _ParTrkLocalVTrunkId_Type(Integer32):
    """Custom type parTrkLocalVTrunkId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ParTrkLocalVTrunkId_Type.__name__ = "Integer32"
_ParTrkLocalVTrunkId_Object = MibTableColumn
parTrkLocalVTrunkId = _ParTrkLocalVTrunkId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 21),
    _ParTrkLocalVTrunkId_Type()
)
parTrkLocalVTrunkId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLocalVTrunkId.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLocalVTrunkId.setDescription("This object specifies the Virtual trunk of the interface card associated with the trunk at the local node. The value of this object is between 1 and 254, inclusive for a virtual trunk and 255 for a physical trunk.")


class _ParTrkRemoteNodeId_Type(Integer32):
    """Custom type parTrkRemoteNodeId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 223),
    )


_ParTrkRemoteNodeId_Type.__name__ = "Integer32"
_ParTrkRemoteNodeId_Object = MibTableColumn
parTrkRemoteNodeId = _ParTrkRemoteNodeId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 22),
    _ParTrkRemoteNodeId_Type()
)
parTrkRemoteNodeId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteNodeId.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteNodeId.setDescription("This object specifies the node number of the node attached to the remote end of the trunk.")


class _ParTrkRemoteTrunkId_Type(Integer32):
    """Custom type parTrkRemoteTrunkId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ParTrkRemoteTrunkId_Type.__name__ = "Integer32"
_ParTrkRemoteTrunkId_Object = MibTableColumn
parTrkRemoteTrunkId = _ParTrkRemoteTrunkId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 23),
    _ParTrkRemoteTrunkId_Type()
)
parTrkRemoteTrunkId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteTrunkId.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteTrunkId.setDescription("This object specifies the logical trunk number at the node on the remote end of the trunk.")


class _ParTrkRemoteSlotNumber_Type(Integer32):
    """Custom type parTrkRemoteSlotNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_ParTrkRemoteSlotNumber_Type.__name__ = "Integer32"
_ParTrkRemoteSlotNumber_Object = MibTableColumn
parTrkRemoteSlotNumber = _ParTrkRemoteSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 24),
    _ParTrkRemoteSlotNumber_Type()
)
parTrkRemoteSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteSlotNumber.setDescription("This object specifies the slot number of the interface card to which the trunk is attached on the remote node.")


class _ParTrkRemotePortNumber_Type(Integer32):
    """Custom type parTrkRemotePortNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ParTrkRemotePortNumber_Type.__name__ = "Integer32"
_ParTrkRemotePortNumber_Object = MibTableColumn
parTrkRemotePortNumber = _ParTrkRemotePortNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 25),
    _ParTrkRemotePortNumber_Type()
)
parTrkRemotePortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemotePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemotePortNumber.setDescription("This object specifies the port number of the interface card to which the trunk is attached on the remote node.")


class _ParTrkRemoteVTrunkId_Type(Integer32):
    """Custom type parTrkRemoteVTrunkId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ParTrkRemoteVTrunkId_Type.__name__ = "Integer32"
_ParTrkRemoteVTrunkId_Object = MibTableColumn
parTrkRemoteVTrunkId = _ParTrkRemoteVTrunkId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 26),
    _ParTrkRemoteVTrunkId_Type()
)
parTrkRemoteVTrunkId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteVTrunkId.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteVTrunkId.setDescription("This object specifies the Virtual trunk of the interface card associated with the trunk at the remote node. The value of this object is between 1 and 254, inclusive for a virtual trunk and 255 for a physical trunk.")
_ParTrkRemoteNodeIP_Type = IpAddress
_ParTrkRemoteNodeIP_Object = MibTableColumn
parTrkRemoteNodeIP = _ParTrkRemoteNodeIP_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 27),
    _ParTrkRemoteNodeIP_Type()
)
parTrkRemoteNodeIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteNodeIP.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteNodeIP.setDescription("This object specifies the IP address for the Remote node, used for communication with NMS")


class _ParTrkRemoteNodeType_Type(Integer32):
    """Custom type parTrkRemoteNodeType based on Integer32"""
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
        *(("ipx", 1),
          ("igx", 2),
          ("bpx", 3),
          ("par", 4),
          ("unknown", 5))
    )


_ParTrkRemoteNodeType_Type.__name__ = "Integer32"
_ParTrkRemoteNodeType_Object = MibTableColumn
parTrkRemoteNodeType = _ParTrkRemoteNodeType_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 28),
    _ParTrkRemoteNodeType_Type()
)
parTrkRemoteNodeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteNodeType.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteNodeType.setDescription("Specifies the type of the node.")
_ParTrkRemoteNodeName_Type = DisplayString
_ParTrkRemoteNodeName_Object = MibTableColumn
parTrkRemoteNodeName = _ParTrkRemoteNodeName_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 29),
    _ParTrkRemoteNodeName_Type()
)
parTrkRemoteNodeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkRemoteNodeName.setStatus("current")
if mibBuilder.loadTexts:
    parTrkRemoteNodeName.setDescription("This object specifies the name of the remote node and is unique among all the nodes in the network.")


class _ParTrkAlarmStatus_Type(Integer32):
    """Custom type parTrkAlarmStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("clear", 1),
          ("minor", 2),
          ("major", 3))
    )


_ParTrkAlarmStatus_Type.__name__ = "Integer32"
_ParTrkAlarmStatus_Object = MibTableColumn
parTrkAlarmStatus = _ParTrkAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 30),
    _ParTrkAlarmStatus_Type()
)
parTrkAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    parTrkAlarmStatus.setDescription("This object specifies the severity of the alarm on the trunk. clear(1) : No Alarm minor(2) : Minor Alarm major(3) : Major Alarm.")


class _ParTrkAlarmType_Type(Integer32):
    """Custom type parTrkAlarmType based on Integer32"""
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
        *(("rsrcunavail", 1),
          ("commfail", 2),
          ("unknown", 3),
          ("failed", 4),
          ("looped", 5))
    )


_ParTrkAlarmType_Type.__name__ = "Integer32"
_ParTrkAlarmType_Object = MibTableColumn
parTrkAlarmType = _ParTrkAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 31),
    _ParTrkAlarmType_Type()
)
parTrkAlarmType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkAlarmType.setStatus("current")
if mibBuilder.loadTexts:
    parTrkAlarmType.setDescription("This object specifies the type of alarm on the trunk. The value of this object has no significance if parTrunkAlarmStatus indicates no alarm. rsrcunavail(1) : resources unavailable indicates that the platform has not provided the resources required to make this interface into a trunk. commfail(2) : communication failure indicates that message exchanged between neighboring nodes on this trunk has failed. unknown (3) : indicates that the alarm type is unknown to PAR, for example if the platform has declared the interface in alarm due to some physical problem with the interface.")
_ParTrkBwCapacity_Type = Integer32
_ParTrkBwCapacity_Object = MibTableColumn
parTrkBwCapacity = _ParTrkBwCapacity_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 32),
    _ParTrkBwCapacity_Type()
)
parTrkBwCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkBwCapacity.setStatus("current")
if mibBuilder.loadTexts:
    parTrkBwCapacity.setDescription("Specifies the bandwidth capacity of the trunk.")
_ParTrkLineLoad_Type = Integer32
_ParTrkLineLoad_Object = MibTableColumn
parTrkLineLoad = _ParTrkLineLoad_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 2, 1, 33),
    _ParTrkLineLoad_Type()
)
parTrkLineLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLineLoad.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLineLoad.setDescription("Specifies the bandwidth used by the connections routed over the trunk.")
_ParTrkLoadTable_Object = MibTable
parTrkLoadTable = _ParTrkLoadTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3)
)
if mibBuilder.loadTexts:
    parTrkLoadTable.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadTable.setDescription("Trunk Load Information")
_ParTrkLoadEntry_Object = MibTableRow
parTrkLoadEntry = _ParTrkLoadEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1)
)
parTrkLoadEntry.setIndexNames(
    (0, "CISCO-WAN-PAR-MIB", "parIfLogicalInterface"),
)
if mibBuilder.loadTexts:
    parTrkLoadEntry.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadEntry.setDescription("Load info for logical interfaces configured as trunks (parIfType nni).")
_ParTrkLoadXmtUsedCbr_Type = Integer32
_ParTrkLoadXmtUsedCbr_Object = MibTableColumn
parTrkLoadXmtUsedCbr = _ParTrkLoadXmtUsedCbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 1),
    _ParTrkLoadXmtUsedCbr_Type()
)
parTrkLoadXmtUsedCbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedCbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedCbr.setDescription("This object specifies the used bandwidth in the transmit direction for CBR traffic.")
_ParTrkLoadRcvUsedCbr_Type = Integer32
_ParTrkLoadRcvUsedCbr_Object = MibTableColumn
parTrkLoadRcvUsedCbr = _ParTrkLoadRcvUsedCbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 2),
    _ParTrkLoadRcvUsedCbr_Type()
)
parTrkLoadRcvUsedCbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedCbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedCbr.setDescription("This object specifies the used bandwidth in the receive direction for CBR traffic")
_ParTrkLoadXmtUsedVbr_Type = Integer32
_ParTrkLoadXmtUsedVbr_Object = MibTableColumn
parTrkLoadXmtUsedVbr = _ParTrkLoadXmtUsedVbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 3),
    _ParTrkLoadXmtUsedVbr_Type()
)
parTrkLoadXmtUsedVbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedVbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedVbr.setDescription("This object specifies the used bandwidth in the transmit direction for VBR traffic.")
_ParTrkLoadRcvUsedVbr_Type = Integer32
_ParTrkLoadRcvUsedVbr_Object = MibTableColumn
parTrkLoadRcvUsedVbr = _ParTrkLoadRcvUsedVbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 4),
    _ParTrkLoadRcvUsedVbr_Type()
)
parTrkLoadRcvUsedVbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedVbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedVbr.setDescription("This object specifies the used bandwidth in the receive direction for VBR traffic.")
_ParTrkLoadXmtUsedAbr_Type = Integer32
_ParTrkLoadXmtUsedAbr_Object = MibTableColumn
parTrkLoadXmtUsedAbr = _ParTrkLoadXmtUsedAbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 5),
    _ParTrkLoadXmtUsedAbr_Type()
)
parTrkLoadXmtUsedAbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedAbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedAbr.setDescription("This object specifies the used bandwidth in the transmit direction for ABR.")
_ParTrkLoadRcvUsedAbr_Type = Integer32
_ParTrkLoadRcvUsedAbr_Object = MibTableColumn
parTrkLoadRcvUsedAbr = _ParTrkLoadRcvUsedAbr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 6),
    _ParTrkLoadRcvUsedAbr_Type()
)
parTrkLoadRcvUsedAbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedAbr.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedAbr.setDescription("This object specifies the used bandwidth in the receive direction for ABR.")
_ParTrkLoadXmtUsedNts_Type = Integer32
_ParTrkLoadXmtUsedNts_Object = MibTableColumn
parTrkLoadXmtUsedNts = _ParTrkLoadXmtUsedNts_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 7),
    _ParTrkLoadXmtUsedNts_Type()
)
parTrkLoadXmtUsedNts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedNts.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedNts.setDescription("This object specifies the used bandwidth in the transmit direction for Non-Time Stamped.")
_ParTrkLoadRcvUsedNts_Type = Integer32
_ParTrkLoadRcvUsedNts_Object = MibTableColumn
parTrkLoadRcvUsedNts = _ParTrkLoadRcvUsedNts_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 8),
    _ParTrkLoadRcvUsedNts_Type()
)
parTrkLoadRcvUsedNts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedNts.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedNts.setDescription("This object specifies the used bandwidth in the receive direction for Non-Time Stamped.")
_ParTrkLoadXmtUsedTs_Type = Integer32
_ParTrkLoadXmtUsedTs_Object = MibTableColumn
parTrkLoadXmtUsedTs = _ParTrkLoadXmtUsedTs_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 9),
    _ParTrkLoadXmtUsedTs_Type()
)
parTrkLoadXmtUsedTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedTs.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedTs.setDescription("This object specifies the used bandwidth in the transmit direction for Time-Stamped.")
_ParTrkLoadRcvUsedTs_Type = Integer32
_ParTrkLoadRcvUsedTs_Object = MibTableColumn
parTrkLoadRcvUsedTs = _ParTrkLoadRcvUsedTs_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 10),
    _ParTrkLoadRcvUsedTs_Type()
)
parTrkLoadRcvUsedTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedTs.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedTs.setDescription("This object specifies the used bandwidth in the receive direction for Time-Stamped.")
_ParTrkLoadXmtUsedVoice_Type = Integer32
_ParTrkLoadXmtUsedVoice_Object = MibTableColumn
parTrkLoadXmtUsedVoice = _ParTrkLoadXmtUsedVoice_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 11),
    _ParTrkLoadXmtUsedVoice_Type()
)
parTrkLoadXmtUsedVoice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedVoice.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedVoice.setDescription("This object specifies the used bandwidth in the transmit direction for Voice.")
_ParTrkLoadRcvUsedVoice_Type = Integer32
_ParTrkLoadRcvUsedVoice_Object = MibTableColumn
parTrkLoadRcvUsedVoice = _ParTrkLoadRcvUsedVoice_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 12),
    _ParTrkLoadRcvUsedVoice_Type()
)
parTrkLoadRcvUsedVoice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedVoice.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedVoice.setDescription("This object specifies the used bandwidth in the receive direction for Voice.")
_ParTrkLoadXmtUsedBdataA_Type = Integer32
_ParTrkLoadXmtUsedBdataA_Object = MibTableColumn
parTrkLoadXmtUsedBdataA = _ParTrkLoadXmtUsedBdataA_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 13),
    _ParTrkLoadXmtUsedBdataA_Type()
)
parTrkLoadXmtUsedBdataA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedBdataA.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedBdataA.setDescription("This object specifies the used bandwidth in the transmit direction for Busty Data A.")
_ParTrkLoadRcvUsedBdataA_Type = Integer32
_ParTrkLoadRcvUsedBdataA_Object = MibTableColumn
parTrkLoadRcvUsedBdataA = _ParTrkLoadRcvUsedBdataA_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 14),
    _ParTrkLoadRcvUsedBdataA_Type()
)
parTrkLoadRcvUsedBdataA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedBdataA.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedBdataA.setDescription("This object specifies the used bandwidth in the receive direction for Bursty Data A.")
_ParTrkLoadXmtUsedBdataB_Type = Integer32
_ParTrkLoadXmtUsedBdataB_Object = MibTableColumn
parTrkLoadXmtUsedBdataB = _ParTrkLoadXmtUsedBdataB_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 15),
    _ParTrkLoadXmtUsedBdataB_Type()
)
parTrkLoadXmtUsedBdataB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedBdataB.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadXmtUsedBdataB.setDescription("This object specifies the used bandwidth in the transmit direction for Bursty Data B.")
_ParTrkLoadRcvUsedBdataB_Type = Integer32
_ParTrkLoadRcvUsedBdataB_Object = MibTableColumn
parTrkLoadRcvUsedBdataB = _ParTrkLoadRcvUsedBdataB_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 16),
    _ParTrkLoadRcvUsedBdataB_Type()
)
parTrkLoadRcvUsedBdataB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedBdataB.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadRcvUsedBdataB.setDescription("This object specifies the used bandwidth in the receive direction for Bursty Data B.")
_ParTrkLoadVccConidsUsed_Type = Integer32
_ParTrkLoadVccConidsUsed_Object = MibTableColumn
parTrkLoadVccConidsUsed = _ParTrkLoadVccConidsUsed_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 17),
    _ParTrkLoadVccConidsUsed_Type()
)
parTrkLoadVccConidsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadVccConidsUsed.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadVccConidsUsed.setDescription("This object specifies the number of conids used for VCCs (not used) on the trunk.")
_ParTrkLoadVpcConidsUsed_Type = Integer32
_ParTrkLoadVpcConidsUsed_Object = MibTableColumn
parTrkLoadVpcConidsUsed = _ParTrkLoadVpcConidsUsed_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 2, 3, 1, 19),
    _ParTrkLoadVpcConidsUsed_Type()
)
parTrkLoadVpcConidsUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parTrkLoadVpcConidsUsed.setStatus("current")
if mibBuilder.loadTexts:
    parTrkLoadVpcConidsUsed.setDescription("This object specifies the number of conids Used for VPCs (not used) on the trunk.")
_ParConnection_ObjectIdentity = ObjectIdentity
parConnection = _ParConnection_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 3)
)
_ParConnectionTable_Object = MibTable
parConnectionTable = _ParConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1)
)
if mibBuilder.loadTexts:
    parConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    parConnectionTable.setDescription("This table contains connections Mastered or slaved by the node.")
_ParConnectionEntry_Object = MibTableRow
parConnectionEntry = _ParConnectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1)
)
parConnectionEntry.setIndexNames(
    (0, "CISCO-WAN-PAR-MIB", "parConnLocalSlot"),
    (0, "CISCO-WAN-PAR-MIB", "parConnLocalPort"),
    (0, "CISCO-WAN-PAR-MIB", "parConnLocalVpi"),
    (0, "CISCO-WAN-PAR-MIB", "parConnLocalVci"),
)
if mibBuilder.loadTexts:
    parConnectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    parConnectionEntry.setDescription("Entries for connections mastered or slaved by the node. Each entry contains Local and remote end information.")


class _ParConnLocalSlot_Type(Integer32):
    """Custom type parConnLocalSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_ParConnLocalSlot_Type.__name__ = "Integer32"
_ParConnLocalSlot_Object = MibTableColumn
parConnLocalSlot = _ParConnLocalSlot_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 1),
    _ParConnLocalSlot_Type()
)
parConnLocalSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnLocalSlot.setStatus("current")
if mibBuilder.loadTexts:
    parConnLocalSlot.setDescription("This object specifies the slot number part of the local endpoint connection address.")


class _ParConnLocalPort_Type(Integer32):
    """Custom type parConnLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ParConnLocalPort_Type.__name__ = "Integer32"
_ParConnLocalPort_Object = MibTableColumn
parConnLocalPort = _ParConnLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 2),
    _ParConnLocalPort_Type()
)
parConnLocalPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    parConnLocalPort.setDescription("This object specifies the port number part of the local endpoint connection address.")


class _ParConnLocalVpi_Type(Integer32):
    """Custom type parConnLocalVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_ParConnLocalVpi_Type.__name__ = "Integer32"
_ParConnLocalVpi_Object = MibTableColumn
parConnLocalVpi = _ParConnLocalVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 3),
    _ParConnLocalVpi_Type()
)
parConnLocalVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnLocalVpi.setStatus("current")
if mibBuilder.loadTexts:
    parConnLocalVpi.setDescription("This object specifies the Virtual Path Identifier part of the local endpoint connection address.")


class _ParConnLocalVci_Type(Integer32):
    """Custom type parConnLocalVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_ParConnLocalVci_Type.__name__ = "Integer32"
_ParConnLocalVci_Object = MibTableColumn
parConnLocalVci = _ParConnLocalVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 4),
    _ParConnLocalVci_Type()
)
parConnLocalVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnLocalVci.setStatus("current")
if mibBuilder.loadTexts:
    parConnLocalVci.setDescription("This object specifies the Virtual Channel Identifier part of the local endpoint connection address.")
_ParConnMasterShip_Type = TruthValue
_ParConnMasterShip_Object = MibTableColumn
parConnMasterShip = _ParConnMasterShip_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 5),
    _ParConnMasterShip_Type()
)
parConnMasterShip.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnMasterShip.setStatus("current")
if mibBuilder.loadTexts:
    parConnMasterShip.setDescription("This object specifies whether this end of the connection is the master or the slave of the connection. The value true(1) signifies the master end and false(2) signifies slave end.")
_ParConnLocalVcIndx_Type = Integer32
_ParConnLocalVcIndx_Object = MibTableColumn
parConnLocalVcIndx = _ParConnLocalVcIndx_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 6),
    _ParConnLocalVcIndx_Type()
)
parConnLocalVcIndx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnLocalVcIndx.setStatus("current")
if mibBuilder.loadTexts:
    parConnLocalVcIndx.setDescription("This object specifies the Virtual Connection Index at this node. It is used by Network Management to correlate this end of the connection with the remote end.")
_ParConnLocalEndpt_Type = DisplayString
_ParConnLocalEndpt_Object = MibTableColumn
parConnLocalEndpt = _ParConnLocalEndpt_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 7),
    _ParConnLocalEndpt_Type()
)
parConnLocalEndpt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnLocalEndpt.setStatus("current")
if mibBuilder.loadTexts:
    parConnLocalEndpt.setDescription("This object specifies the actual physical connection endpoint at the local node.")
_ParConnRemoteNodeName_Type = DisplayString
_ParConnRemoteNodeName_Object = MibTableColumn
parConnRemoteNodeName = _ParConnRemoteNodeName_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 8),
    _ParConnRemoteNodeName_Type()
)
parConnRemoteNodeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemoteNodeName.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemoteNodeName.setDescription("This object specifies the node name of the remote endpoint. For a intra-switch connection or feeder connection this object would specify the self node name.")


class _ParConnRemoteSlot_Type(Integer32):
    """Custom type parConnRemoteSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_ParConnRemoteSlot_Type.__name__ = "Integer32"
_ParConnRemoteSlot_Object = MibTableColumn
parConnRemoteSlot = _ParConnRemoteSlot_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 9),
    _ParConnRemoteSlot_Type()
)
parConnRemoteSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemoteSlot.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemoteSlot.setDescription("This object specifies the slot number part of the remote endpoint connection address.")


class _ParConnRemotePort_Type(Integer32):
    """Custom type parConnRemotePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ParConnRemotePort_Type.__name__ = "Integer32"
_ParConnRemotePort_Object = MibTableColumn
parConnRemotePort = _ParConnRemotePort_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 10),
    _ParConnRemotePort_Type()
)
parConnRemotePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemotePort.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemotePort.setDescription("This object specifies the port number part of the remote endpoint connection address.")
_ParConnRemoteVpi_Type = Integer32
_ParConnRemoteVpi_Object = MibTableColumn
parConnRemoteVpi = _ParConnRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 11),
    _ParConnRemoteVpi_Type()
)
parConnRemoteVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemoteVpi.setDescription("This object specifies the VPI part of the remote endpoint connection address.")
_ParConnRemoteVci_Type = Integer32
_ParConnRemoteVci_Object = MibTableColumn
parConnRemoteVci = _ParConnRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 12),
    _ParConnRemoteVci_Type()
)
parConnRemoteVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemoteVci.setDescription("This object specifies the VCI part of the remote endpoint connection address.")
_ParConnRemoteVcIndx_Type = Integer32
_ParConnRemoteVcIndx_Object = MibTableColumn
parConnRemoteVcIndx = _ParConnRemoteVcIndx_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 13),
    _ParConnRemoteVcIndx_Type()
)
parConnRemoteVcIndx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemoteVcIndx.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemoteVcIndx.setDescription("This object specifies the Virtual Connection Index at the remote node. It is used by Network Management to correlate this end of the connection with the remote end..")


class _ParConnOperStatus_Type(Integer32):
    """Custom type parConnOperStatus based on Integer32"""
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
        *(("routed", 1),
          ("unrouted", 2),
          ("lmifail", 3),
          ("unknown", 4))
    )


_ParConnOperStatus_Type.__name__ = "Integer32"
_ParConnOperStatus_Object = MibTableColumn
parConnOperStatus = _ParConnOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 14),
    _ParConnOperStatus_Type()
)
parConnOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    parConnOperStatus.setDescription("This object specifies the status of connection as known and determined by PAR. The status shall be OK if there is an A-bit alarm on the connection.")


class _ParConnAdminStatus_Type(Integer32):
    """Custom type parConnAdminStatus based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("up", 2),
          ("reroute", 3))
    )


_ParConnAdminStatus_Type.__name__ = "Integer32"
_ParConnAdminStatus_Object = MibTableColumn
parConnAdminStatus = _ParConnAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 15),
    _ParConnAdminStatus_Type()
)
parConnAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parConnAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    parConnAdminStatus.setDescription("This object is used by the operator to reroute or down/up a connection. The value of this object is up(1) when the connection is created. If the value of the object is set to down(1) the connection is derouted (if it is routed) and parConnOperStatus object is set to not routed. If the value of the object is up (2) and it is set to reroute(3) the connection is derouted and attempt is made to reroute the connection. If the value of the object is down (1) and the it is set to reroute (3), no action is performed and the object's value does not changes. If the value of object is down(1) and is set to up(2), an attempt is made to reroute the connection.")
_ParConnRoute_Type = DisplayString
_ParConnRoute_Object = MibTableColumn
parConnRoute = _ParConnRoute_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 16),
    _ParConnRoute_Type()
)
parConnRoute.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRoute.setStatus("current")
if mibBuilder.loadTexts:
    parConnRoute.setDescription("This object specifies the current path on which the connection is routed. A value of this object is valid only if parConnOperStatus is routed. The Null string specifies that the connection is not routed. Format: Nodename {Trk--Trk Nodename} Where: Nodename = up to 8 characters, Trk = slot.port.vtrk, slot = 1 or 2 characters, port = 1 or two characters, and vtrk = 1 or two characters and is optional. The portion of the format shown in braces {like this} can be repeated up to 10 times.")
_ParConnRemoteEndpt_Type = DisplayString
_ParConnRemoteEndpt_Object = MibTableColumn
parConnRemoteEndpt = _ParConnRemoteEndpt_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 17),
    _ParConnRemoteEndpt_Type()
)
parConnRemoteEndpt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRemoteEndpt.setStatus("current")
if mibBuilder.loadTexts:
    parConnRemoteEndpt.setDescription("This object specifies the actual physical connection endpoint at the remote end of the connection. It shall be known only if the connection is a local(DAX) connection.")
_ParPrefRoute_Type = DisplayString
_ParPrefRoute_Object = MibTableColumn
parPrefRoute = _ParPrefRoute_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 18),
    _ParPrefRoute_Type()
)
parPrefRoute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parPrefRoute.setStatus("current")
if mibBuilder.loadTexts:
    parPrefRoute.setDescription("This object specifies the preferred path for the connection. The Null string specifies that the connection does not have a preferred route. Format: Nodename {Trk--Trk Nodename} Where: Nodename = up to 8 characters, Trk = slot.port.vtrk, slot = 1 or 2 characters, port = 1 or two characters, and vtrk = 1 or two characters and is optional. The portion of the format shown in braces {like this} can be repeated up to 10 times.")


class _ParConnFailRsn_Type(Integer32):
    """Custom type parConnFailRsn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("hwalm", 2),
          ("abitalm", 3),
          ("lmifail", 4),
          ("rrtfail", 5),
          ("incomplete", 6))
    )


_ParConnFailRsn_Type.__name__ = "Integer32"
_ParConnFailRsn_Object = MibTableColumn
parConnFailRsn = _ParConnFailRsn_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 19),
    _ParConnFailRsn_Type()
)
parConnFailRsn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnFailRsn.setStatus("current")
if mibBuilder.loadTexts:
    parConnFailRsn.setDescription("This object specifies a reason code for the failure of the connection.")
_ParRrtFailRsn_Type = DisplayString
_ParRrtFailRsn_Object = MibTableColumn
parRrtFailRsn = _ParRrtFailRsn_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 20),
    _ParRrtFailRsn_Type()
)
parRrtFailRsn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parRrtFailRsn.setStatus("current")
if mibBuilder.loadTexts:
    parRrtFailRsn.setDescription("This object specifies the Reason of failure of a connection to route.")


class _ParConnRstrTyp_Type(Integer32):
    """Custom type parConnRstrTyp based on Integer32"""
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
        *(("norestrict", 1),
          ("terrestrict", 2),
          ("satrestrict", 3),
          ("undefrestrict", 4))
    )


_ParConnRstrTyp_Type.__name__ = "Integer32"
_ParConnRstrTyp_Object = MibTableColumn
parConnRstrTyp = _ParConnRstrTyp_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 21),
    _ParConnRstrTyp_Type()
)
parConnRstrTyp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRstrTyp.setStatus("current")
if mibBuilder.loadTexts:
    parConnRstrTyp.setDescription("This object specifies the Route restriction of a connection.")
_ParConnRstrZcs_Type = TruthValue
_ParConnRstrZcs_Object = MibTableColumn
parConnRstrZcs = _ParConnRstrZcs_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 22),
    _ParConnRstrZcs_Type()
)
parConnRstrZcs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnRstrZcs.setStatus("current")
if mibBuilder.loadTexts:
    parConnRstrZcs.setDescription("This object specifies whether ZCS lines should be avoided or not.")


class _ParConnCos_Type(Integer32):
    """Custom type parConnCos based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_ParConnCos_Type.__name__ = "Integer32"
_ParConnCos_Object = MibTableColumn
parConnCos = _ParConnCos_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 3, 1, 1, 23),
    _ParConnCos_Type()
)
parConnCos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parConnCos.setStatus("current")
if mibBuilder.loadTexts:
    parConnCos.setDescription("This object specifies the COS for the connection.")
_ParNetworkClock_ObjectIdentity = ObjectIdentity
parNetworkClock = _ParNetworkClock_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 4)
)
_ParClockTable_Object = MibTable
parClockTable = _ParClockTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1)
)
if mibBuilder.loadTexts:
    parClockTable.setStatus("current")
if mibBuilder.loadTexts:
    parClockTable.setDescription("Table of clock sources available to PAR")
_ParClockEntry_Object = MibTableRow
parClockEntry = _ParClockEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1)
)
parClockEntry.setIndexNames(
    (0, "CISCO-WAN-PAR-MIB", "parClockIndex"),
)
if mibBuilder.loadTexts:
    parClockEntry.setStatus("current")
if mibBuilder.loadTexts:
    parClockEntry.setDescription("Each entry represent a clock source available to PAR")


class _ParClockIndex_Type(Integer32):
    """Custom type parClockIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_ParClockIndex_Type.__name__ = "Integer32"
_ParClockIndex_Object = MibTableColumn
parClockIndex = _ParClockIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1, 1),
    _ParClockIndex_Type()
)
parClockIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parClockIndex.setStatus("current")
if mibBuilder.loadTexts:
    parClockIndex.setDescription("This clock index is assigned by PAR.")


class _ParClockType_Type(Integer32):
    """Custom type parClockType based on Integer32"""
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
        *(("primary", 1),
          ("secondary", 2),
          ("tertiary", 3),
          ("null", 4))
    )


_ParClockType_Type.__name__ = "Integer32"
_ParClockType_Object = MibTableColumn
parClockType = _ParClockType_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1, 2),
    _ParClockType_Type()
)
parClockType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parClockType.setStatus("current")
if mibBuilder.loadTexts:
    parClockType.setDescription("Specifies the type of clock.")


class _ParClockSource_Type(Integer32):
    """Custom type parClockSource based on Integer32"""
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
        *(("internal", 1),
          ("interface", 2),
          ("external", 3))
    )


_ParClockSource_Type.__name__ = "Integer32"
_ParClockSource_Object = MibTableColumn
parClockSource = _ParClockSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1, 3),
    _ParClockSource_Type()
)
parClockSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parClockSource.setStatus("current")
if mibBuilder.loadTexts:
    parClockSource.setDescription("Specifies source of the clock.")


class _ParClockCurSource_Type(TruthValue):
    """Custom type parClockCurSource based on TruthValue"""
    defaultValue = 2


_ParClockCurSource_Type.__name__ = "TruthValue"
_ParClockCurSource_Object = MibTableColumn
parClockCurSource = _ParClockCurSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1, 4),
    _ParClockCurSource_Type()
)
parClockCurSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parClockCurSource.setStatus("current")
if mibBuilder.loadTexts:
    parClockCurSource.setDescription("Specifies whether clock source is a current clock source or not. The value is true if the cloock source is current and false otherwise")
_ParClockSourceId_Type = Integer32
_ParClockSourceId_Object = MibTableColumn
parClockSourceId = _ParClockSourceId_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1, 5),
    _ParClockSourceId_Type()
)
parClockSourceId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parClockSourceId.setStatus("current")
if mibBuilder.loadTexts:
    parClockSourceId.setDescription("Specifies identification of the clock - for example - if clock source is `Interface' then this field will carry logical interface number")
_ParClockPath_Type = DisplayString
_ParClockPath_Object = MibTableColumn
parClockPath = _ParClockPath_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 4, 1, 1, 6),
    _ParClockPath_Type()
)
parClockPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parClockPath.setStatus("current")
if mibBuilder.loadTexts:
    parClockPath.setDescription("Describes the path used for clock synchronization")
_ParConfigParms_ObjectIdentity = ObjectIdentity
parConfigParms = _ParConfigParms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5)
)
_ParVsiConfigParms_ObjectIdentity = ObjectIdentity
parVsiConfigParms = _ParVsiConfigParms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 1)
)
_ParCmParms_ObjectIdentity = ObjectIdentity
parCmParms = _ParCmParms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2)
)


class _ParCmParmsMaxRoutingBundle_Type(Integer32):
    """Custom type parCmParmsMaxRoutingBundle based on Integer32"""
    defaultValue = 24


_ParCmParmsMaxRoutingBundle_Type.__name__ = "Integer32"
_ParCmParmsMaxRoutingBundle_Object = MibScalar
parCmParmsMaxRoutingBundle = _ParCmParmsMaxRoutingBundle_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 1),
    _ParCmParmsMaxRoutingBundle_Type()
)
parCmParmsMaxRoutingBundle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsMaxRoutingBundle.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsMaxRoutingBundle.setDescription("This object specifies the maximum number of connections that can be routed in one routing cycle.")


class _ParCmParmsRerouteTimer_Type(Integer32):
    """Custom type parCmParmsRerouteTimer based on Integer32"""
    defaultValue = 0


_ParCmParmsRerouteTimer_Type.__name__ = "Integer32"
_ParCmParmsRerouteTimer_Object = MibScalar
parCmParmsRerouteTimer = _ParCmParmsRerouteTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 2),
    _ParCmParmsRerouteTimer_Type()
)
parCmParmsRerouteTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsRerouteTimer.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsRerouteTimer.setDescription("This object specifies the minimum time after which a connection is routed once it has been successfully routed.")


class _ParCmParmsResetTimer_Type(TruthValue):
    """Custom type parCmParmsResetTimer based on TruthValue"""
    defaultValue = 1


_ParCmParmsResetTimer_Type.__name__ = "TruthValue"
_ParCmParmsResetTimer_Object = MibScalar
parCmParmsResetTimer = _ParCmParmsResetTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 3),
    _ParCmParmsResetTimer_Type()
)
parCmParmsResetTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsResetTimer.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsResetTimer.setDescription("This object specifies whether the reroute timer should be reset if the path for routed connection failed. If the value of the object is true(1), the timer is reset on detecting path fail.")


class _ParCmParmsDnUpPerPass_Type(Integer32):
    """Custom type parCmParmsDnUpPerPass based on Integer32"""
    defaultValue = 50


_ParCmParmsDnUpPerPass_Type.__name__ = "Integer32"
_ParCmParmsDnUpPerPass_Object = MibScalar
parCmParmsDnUpPerPass = _ParCmParmsDnUpPerPass_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 4),
    _ParCmParmsDnUpPerPass_Type()
)
parCmParmsDnUpPerPass.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsDnUpPerPass.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsDnUpPerPass.setDescription("This object specifies the maximum number of connections that are upped or down in one schedule of down connection state machine.")


class _ParCmParmsDnUpTimer_Type(Integer32):
    """Custom type parCmParmsDnUpTimer based on Integer32"""
    defaultValue = 30000


_ParCmParmsDnUpTimer_Type.__name__ = "Integer32"
_ParCmParmsDnUpTimer_Object = MibScalar
parCmParmsDnUpTimer = _ParCmParmsDnUpTimer_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 5),
    _ParCmParmsDnUpTimer_Type()
)
parCmParmsDnUpTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsDnUpTimer.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsDnUpTimer.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parCmParmsDnUpTimer.setDescription("This object specifies the minimum time interval (in milliseconds) between two schedules of the down connection state machine.")


class _ParCmParmsRrtErrsPerCycle_Type(Integer32):
    """Custom type parCmParmsRrtErrsPerCycle based on Integer32"""
    defaultValue = 50


_ParCmParmsRrtErrsPerCycle_Type.__name__ = "Integer32"
_ParCmParmsRrtErrsPerCycle_Object = MibScalar
parCmParmsRrtErrsPerCycle = _ParCmParmsRrtErrsPerCycle_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 6),
    _ParCmParmsRrtErrsPerCycle_Type()
)
parCmParmsRrtErrsPerCycle.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsRrtErrsPerCycle.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsRrtErrsPerCycle.setDescription("This object specifies the threshold for number of failures to route a connection before it is moved into the wait group. If the value of this object is zero, the feature is disabled.")


class _ParCmParmsRrtCycleInterval_Type(Integer32):
    """Custom type parCmParmsRrtCycleInterval based on Integer32"""
    defaultValue = 5


_ParCmParmsRrtCycleInterval_Type.__name__ = "Integer32"
_ParCmParmsRrtCycleInterval_Object = MibScalar
parCmParmsRrtCycleInterval = _ParCmParmsRrtCycleInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 7),
    _ParCmParmsRrtCycleInterval_Type()
)
parCmParmsRrtCycleInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsRrtCycleInterval.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsRrtCycleInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    parCmParmsRrtCycleInterval.setDescription("This object specifies the time (in minutes) for which no attempt is made to route a connection in the wait group.")


class _ParCmParmsMaxRrtCycles_Type(Integer32):
    """Custom type parCmParmsMaxRrtCycles based on Integer32"""
    defaultValue = 10


_ParCmParmsMaxRrtCycles_Type.__name__ = "Integer32"
_ParCmParmsMaxRrtCycles_Object = MibScalar
parCmParmsMaxRrtCycles = _ParCmParmsMaxRrtCycles_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 8),
    _ParCmParmsMaxRrtCycles_Type()
)
parCmParmsMaxRrtCycles.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsMaxRrtCycles.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsMaxRrtCycles.setDescription("This object specifies the number of times a connection is added to the wait group before declaring it unroutable.")


class _ParCmParmsRrtPauseTime_Type(Integer32):
    """Custom type parCmParmsRrtPauseTime based on Integer32"""
    defaultValue = 0


_ParCmParmsRrtPauseTime_Type.__name__ = "Integer32"
_ParCmParmsRrtPauseTime_Object = MibScalar
parCmParmsRrtPauseTime = _ParCmParmsRrtPauseTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 9),
    _ParCmParmsRrtPauseTime_Type()
)
parCmParmsRrtPauseTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsRrtPauseTime.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsRrtPauseTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parCmParmsRrtPauseTime.setDescription("This object specifies the time interval (in milliseconds) between two routing cycles.")


class _ParCmParmsMaxUpdates_Type(Integer32):
    """Custom type parCmParmsMaxUpdates based on Integer32"""
    defaultValue = 10


_ParCmParmsMaxUpdates_Type.__name__ = "Integer32"
_ParCmParmsMaxUpdates_Object = MibScalar
parCmParmsMaxUpdates = _ParCmParmsMaxUpdates_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 10),
    _ParCmParmsMaxUpdates_Type()
)
parCmParmsMaxUpdates.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsMaxUpdates.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsMaxUpdates.setDescription("This object specifies the maximum number of connection management updates that are sent by the node in schedule..")


class _ParCmParmsRerouteGroups_Type(Integer32):
    """Custom type parCmParmsRerouteGroups based on Integer32"""
    defaultValue = 50


_ParCmParmsRerouteGroups_Type.__name__ = "Integer32"
_ParCmParmsRerouteGroups_Object = MibScalar
parCmParmsRerouteGroups = _ParCmParmsRerouteGroups_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 11),
    _ParCmParmsRerouteGroups_Type()
)
parCmParmsRerouteGroups.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsRerouteGroups.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsRerouteGroups.setDescription("This object specifies the total number of reroute groups.")


class _ParCmParmsMinRrGroupSize_Type(Integer32):
    """Custom type parCmParmsMinRrGroupSize based on Integer32"""
    defaultValue = 0


_ParCmParmsMinRrGroupSize_Type.__name__ = "Integer32"
_ParCmParmsMinRrGroupSize_Object = MibScalar
parCmParmsMinRrGroupSize = _ParCmParmsMinRrGroupSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 12),
    _ParCmParmsMinRrGroupSize_Type()
)
parCmParmsMinRrGroupSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsMinRrGroupSize.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsMinRrGroupSize.setDescription("This object specifies the minimum size of reroute group in Cell Load Units.")


class _ParCmParmsRrGroupInc_Type(Integer32):
    """Custom type parCmParmsRrGroupInc based on Integer32"""
    defaultValue = 100


_ParCmParmsRrGroupInc_Type.__name__ = "Integer32"
_ParCmParmsRrGroupInc_Object = MibScalar
parCmParmsRrGroupInc = _ParCmParmsRrGroupInc_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 13),
    _ParCmParmsRrGroupInc_Type()
)
parCmParmsRrGroupInc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsRrGroupInc.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsRrGroupInc.setDescription("This object specifies the increment of reroute group size (in Cell Load Units) between adjacent groups.")


class _ParCmParmsCostBased_Type(TruthValue):
    """Custom type parCmParmsCostBased based on TruthValue"""
    defaultValue = 2


_ParCmParmsCostBased_Type.__name__ = "TruthValue"
_ParCmParmsCostBased_Object = MibScalar
parCmParmsCostBased = _ParCmParmsCostBased_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 14),
    _ParCmParmsCostBased_Type()
)
parCmParmsCostBased.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsCostBased.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsCostBased.setDescription("This object can be configured to enable or disable cost based routing feature. If the value of this object is true(1), the feature is enabled else it is disabled.")


class _ParCmParmsUseCache_Type(TruthValue):
    """Custom type parCmParmsUseCache based on TruthValue"""
    defaultValue = 2


_ParCmParmsUseCache_Type.__name__ = "TruthValue"
_ParCmParmsUseCache_Object = MibScalar
parCmParmsUseCache = _ParCmParmsUseCache_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 15),
    _ParCmParmsUseCache_Type()
)
parCmParmsUseCache.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsUseCache.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsUseCache.setDescription("This object can be configured to enable or disable hop based route selection from using cache of precomputed routes. If the value of this object is true(1), the feature is enabled else it is disabled.")


class _ParCmParmsUseDelay_Type(TruthValue):
    """Custom type parCmParmsUseDelay based on TruthValue"""
    defaultValue = 2


_ParCmParmsUseDelay_Type.__name__ = "TruthValue"
_ParCmParmsUseDelay_Object = MibScalar
parCmParmsUseDelay = _ParCmParmsUseDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 16),
    _ParCmParmsUseDelay_Type()
)
parCmParmsUseDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmsUseDelay.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmsUseDelay.setDescription("This object can be configured to enable or disable cost based route selection from considering end-to-end delay associated with the routes. If the value of this object is true(1), the delay would be considered otherwise daley would not be considered during routing of connection.")


class _ParCmParmMaxViaCons_Type(Integer32):
    """Custom type parCmParmMaxViaCons based on Integer32"""
    defaultValue = 50000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 80000),
    )


_ParCmParmMaxViaCons_Type.__name__ = "Integer32"
_ParCmParmMaxViaCons_Object = MibScalar
parCmParmMaxViaCons = _ParCmParmMaxViaCons_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 2, 17),
    _ParCmParmMaxViaCons_Type()
)
parCmParmMaxViaCons.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parCmParmMaxViaCons.setStatus("current")
if mibBuilder.loadTexts:
    parCmParmMaxViaCons.setDescription("This object specifies the maximum number of via user connections that can be routed through the node.")
_ParMnUpdt_ObjectIdentity = ObjectIdentity
parMnUpdt = _ParMnUpdt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 3)
)


class _ParMnUpdtInterval_Type(Integer32):
    """Custom type parMnUpdtInterval based on Integer32"""
    defaultValue = 15


_ParMnUpdtInterval_Type.__name__ = "Integer32"
_ParMnUpdtInterval_Object = MibScalar
parMnUpdtInterval = _ParMnUpdtInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 3, 1),
    _ParMnUpdtInterval_Type()
)
parMnUpdtInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parMnUpdtInterval.setStatus("current")
if mibBuilder.loadTexts:
    parMnUpdtInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    parMnUpdtInterval.setDescription("This object specifies the timer interval (in seconds) for the current update state machine.")


class _ParMnUpdtNodesPerInt_Type(Integer32):
    """Custom type parMnUpdtNodesPerInt based on Integer32"""
    defaultValue = 20


_ParMnUpdtNodesPerInt_Type.__name__ = "Integer32"
_ParMnUpdtNodesPerInt_Object = MibScalar
parMnUpdtNodesPerInt = _ParMnUpdtNodesPerInt_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 3, 2),
    _ParMnUpdtNodesPerInt_Type()
)
parMnUpdtNodesPerInt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parMnUpdtNodesPerInt.setStatus("current")
if mibBuilder.loadTexts:
    parMnUpdtNodesPerInt.setDescription("This object specifies the maximum number of nodes to which current updates can be sent per interval.")


class _ParMnUpdtBatchSend_Type(TruthValue):
    """Custom type parMnUpdtBatchSend based on TruthValue"""
    defaultValue = 1


_ParMnUpdtBatchSend_Type.__name__ = "TruthValue"
_ParMnUpdtBatchSend_Object = MibScalar
parMnUpdtBatchSend = _ParMnUpdtBatchSend_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 3, 3),
    _ParMnUpdtBatchSend_Type()
)
parMnUpdtBatchSend.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parMnUpdtBatchSend.setStatus("current")
if mibBuilder.loadTexts:
    parMnUpdtBatchSend.setDescription("This object specifies whether current updates to any node are sent one at a time or all in one go. If the value of this object is true(1), all current updates are sent to the node simultaneously. If the value of this object is False, current updates are sent one at a time.")
_ParSwFunc_ObjectIdentity = ObjectIdentity
parSwFunc = _ParSwFunc_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 4)
)


class _ParSwFuncAbrVsvd_Type(TruthValue):
    """Custom type parSwFuncAbrVsvd based on TruthValue"""
    defaultValue = 2


_ParSwFuncAbrVsvd_Type.__name__ = "TruthValue"
_ParSwFuncAbrVsvd_Object = MibScalar
parSwFuncAbrVsvd = _ParSwFuncAbrVsvd_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 4, 1),
    _ParSwFuncAbrVsvd_Type()
)
parSwFuncAbrVsvd.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSwFuncAbrVsvd.setStatus("current")
if mibBuilder.loadTexts:
    parSwFuncAbrVsvd.setDescription("This object enables/disables the ABR standard with VSVD. The feature is enabled if the value of the object is true(1).")


class _ParSwFuncNodeType_Type(Integer32):
    """Custom type parSwFuncNodeType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("routing", 1),
          ("feeder", 2))
    )


_ParSwFuncNodeType_Type.__name__ = "Integer32"
_ParSwFuncNodeType_Object = MibScalar
parSwFuncNodeType = _ParSwFuncNodeType_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 4, 2),
    _ParSwFuncNodeType_Type()
)
parSwFuncNodeType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSwFuncNodeType.setStatus("current")
if mibBuilder.loadTexts:
    parSwFuncNodeType.setDescription("This object specifies whether the node is a routing node or a feeder node. To configure the node from a routing(1) node to feeder(2) node the node should be part of a single node network. To configure the node from feeder node to routing node, there should be no feeder trunk attached to the node.")
_ParOnOff_ObjectIdentity = ObjectIdentity
parOnOff = _ParOnOff_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5)
)


class _ParOnOffBackgroundUpdt_Type(TruthValue):
    """Custom type parOnOffBackgroundUpdt based on TruthValue"""
    defaultValue = 2


_ParOnOffBackgroundUpdt_Type.__name__ = "TruthValue"
_ParOnOffBackgroundUpdt_Object = MibScalar
parOnOffBackgroundUpdt = _ParOnOffBackgroundUpdt_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 1),
    _ParOnOffBackgroundUpdt_Type()
)
parOnOffBackgroundUpdt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffBackgroundUpdt.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffBackgroundUpdt.setDescription("This object can be used to enable or disable Background updates. If the value of the object is true(1), background updates are enabled; otherwise they are disabled.")


class _ParOnOffDynamicBwAlloc_Type(TruthValue):
    """Custom type parOnOffDynamicBwAlloc based on TruthValue"""
    defaultValue = 1


_ParOnOffDynamicBwAlloc_Type.__name__ = "TruthValue"
_ParOnOffDynamicBwAlloc_Object = MibScalar
parOnOffDynamicBwAlloc = _ParOnOffDynamicBwAlloc_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 2),
    _ParOnOffDynamicBwAlloc_Type()
)
parOnOffDynamicBwAlloc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffDynamicBwAlloc.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffDynamicBwAlloc.setDescription("This object can be used to enable or disable Bandwidth state machine. If the value of the object is true(1), bandwidth state machine is enabled; otherwise it is disabled.")


class _ParOnOffCmUpdts_Type(TruthValue):
    """Custom type parOnOffCmUpdts based on TruthValue"""
    defaultValue = 1


_ParOnOffCmUpdts_Type.__name__ = "TruthValue"
_ParOnOffCmUpdts_Object = MibScalar
parOnOffCmUpdts = _ParOnOffCmUpdts_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 3),
    _ParOnOffCmUpdts_Type()
)
parOnOffCmUpdts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffCmUpdts.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffCmUpdts.setDescription("This object can be used to enable or disable connection management updates. If the value of the object is true(1), connection management updates are enabled; otherwise they are disabled.")


class _ParOnOffRouting_Type(TruthValue):
    """Custom type parOnOffRouting based on TruthValue"""
    defaultValue = 1


_ParOnOffRouting_Type.__name__ = "TruthValue"
_ParOnOffRouting_Object = MibScalar
parOnOffRouting = _ParOnOffRouting_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 4),
    _ParOnOffRouting_Type()
)
parOnOffRouting.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffRouting.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffRouting.setDescription("This object can be used to enable or disable connection routing. If the value of the object is true(1), routing is enabled; otherwise it is disabled.")


class _ParOnOffCommFailTest_Type(TruthValue):
    """Custom type parOnOffCommFailTest based on TruthValue"""
    defaultValue = 1


_ParOnOffCommFailTest_Type.__name__ = "TruthValue"
_ParOnOffCommFailTest_Object = MibScalar
parOnOffCommFailTest = _ParOnOffCommFailTest_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 5),
    _ParOnOffCommFailTest_Type()
)
parOnOffCommFailTest.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffCommFailTest.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffCommFailTest.setDescription("This object can be used to enable or disable Comm Fail Test. If the value of the object is true(1), Comm Fail test is enabled; otherwise it is disabled.")


class _ParOnOffDrtDelay_Type(TruthValue):
    """Custom type parOnOffDrtDelay based on TruthValue"""
    defaultValue = 1


_ParOnOffDrtDelay_Type.__name__ = "TruthValue"
_ParOnOffDrtDelay_Object = MibScalar
parOnOffDrtDelay = _ParOnOffDrtDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 6),
    _ParOnOffDrtDelay_Type()
)
parOnOffDrtDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffDrtDelay.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffDrtDelay.setDescription("This object can be used to enable or disable Deroute Delay feature. If the value of the object is true(1) Derote delay feature is enabled; otherwise it is disabled.")


class _ParOnOffRenumRec_Type(TruthValue):
    """Custom type parOnOffRenumRec based on TruthValue"""
    defaultValue = 2


_ParOnOffRenumRec_Type.__name__ = "TruthValue"
_ParOnOffRenumRec_Object = MibScalar
parOnOffRenumRec = _ParOnOffRenumRec_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 7),
    _ParOnOffRenumRec_Type()
)
parOnOffRenumRec.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffRenumRec.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffRenumRec.setDescription("This object can be used to enable or disable Renumber recovery feature. If the value of the object is true(1), renumber recovery feature is enabled; otherwise it is disabled.")


class _ParOnOffCommBreak_Type(TruthValue):
    """Custom type parOnOffCommBreak based on TruthValue"""
    defaultValue = 2


_ParOnOffCommBreak_Type.__name__ = "TruthValue"
_ParOnOffCommBreak_Object = MibScalar
parOnOffCommBreak = _ParOnOffCommBreak_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 5, 8),
    _ParOnOffCommBreak_Type()
)
parOnOffCommBreak.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parOnOffCommBreak.setStatus("current")
if mibBuilder.loadTexts:
    parOnOffCommBreak.setDescription("This object can be used to enable or disable Comm Break Test. If the value of the object is true(1), Comm Break Test feature is enabled; otherwise it is disabled.")
_ParSysParms_ObjectIdentity = ObjectIdentity
parSysParms = _ParSysParms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6)
)


class _ParSysParmsTsPacketAge_Type(Integer32):
    """Custom type parSysParmsTsPacketAge based on Integer32"""
    defaultValue = 64

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_ParSysParmsTsPacketAge_Type.__name__ = "Integer32"
_ParSysParmsTsPacketAge_Object = MibScalar
parSysParmsTsPacketAge = _ParSysParmsTsPacketAge_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 1),
    _ParSysParmsTsPacketAge_Type()
)
parSysParmsTsPacketAge.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSysParmsTsPacketAge.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsTsPacketAge.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsTsPacketAge.setDescription("Time Stamped packets older than this value (in milliseconds)are discarded. This is a network wide parameter.")


class _ParSysParmsConnFail_Type(TruthValue):
    """Custom type parSysParmsConnFail based on TruthValue"""
    defaultValue = 2


_ParSysParmsConnFail_Type.__name__ = "TruthValue"
_ParSysParmsConnFail_Object = MibScalar
parSysParmsConnFail = _ParSysParmsConnFail_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 2),
    _ParSysParmsConnFail_Type()
)
parSysParmsConnFail.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSysParmsConnFail.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsConnFail.setDescription("This object specifies whether the connections to a node should be failed when comm fail is declared with the node. If the value of this object is true(1), the connection will be failed. This is a network wide parameter.")
_ParSysParmsVcPollRate_Type = Integer32
_ParSysParmsVcPollRate_Object = MibScalar
parSysParmsVcPollRate = _ParSysParmsVcPollRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 3),
    _ParSysParmsVcPollRate_Type()
)
parSysParmsVcPollRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsVcPollRate.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsVcPollRate.setDescription("This object specifies the rate at which VC statistics are to be polled. This is a network wide parameter. For Portable AutoRoute statistic collections would be done by platform software.")
_ParSysParmsMaxVDelay_Type = Integer32
_ParSysParmsMaxVDelay_Object = MibScalar
parSysParmsMaxVDelay = _ParSysParmsMaxVDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 4),
    _ParSysParmsMaxVDelay_Type()
)
parSysParmsMaxVDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxVDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxVDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxVDelay.setDescription("This object specifies the maximum delay for voice connection with VAD enabled in milli-seconds. This is a network wide parameter.")
_ParSysParmsMaxCDelay_Type = Integer32
_ParSysParmsMaxCDelay_Object = MibScalar
parSysParmsMaxCDelay = _ParSysParmsMaxCDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 5),
    _ParSysParmsMaxCDelay_Type()
)
parSysParmsMaxCDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxCDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxCDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxCDelay.setDescription("This object specifies the maximum delay for ADPCM compressed voice connection with VAD enabled in milli-seconds. This is a network wide parameter.")
_ParSysParmsMaxDDelay_Type = Integer32
_ParSysParmsMaxDDelay_Object = MibScalar
parSysParmsMaxDDelay = _ParSysParmsMaxDDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 6),
    _ParSysParmsMaxDDelay_Type()
)
parSysParmsMaxDDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxDDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxDDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxDDelay.setDescription("This object specifies the maximum delay for data connection in milli-seconds. This is a network wide parameter.")
_ParSysParmsMaxADelay_Type = Integer32
_ParSysParmsMaxADelay_Object = MibScalar
parSysParmsMaxADelay = _ParSysParmsMaxADelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 7),
    _ParSysParmsMaxADelay_Type()
)
parSysParmsMaxADelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxADelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxADelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxADelay.setDescription("This object specifies the maximum delay for ADPCM compressed voice connection in milli-seconds. This is a network wide parameter.")
_ParSysParmsMaxHsdDelay_Type = Integer32
_ParSysParmsMaxHsdDelay_Object = MibScalar
parSysParmsMaxHsdDelay = _ParSysParmsMaxHsdDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 8),
    _ParSysParmsMaxHsdDelay_Type()
)
parSysParmsMaxHsdDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxHsdDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxHsdDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxHsdDelay.setDescription("This object specifies the maximum delay for High Speed data connection in milli-seconds. This is a network wide parameter.")
_ParSysParmsDeEnable_Type = TruthValue
_ParSysParmsDeEnable_Object = MibScalar
parSysParmsDeEnable = _ParSysParmsDeEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 9),
    _ParSysParmsDeEnable_Type()
)
parSysParmsDeEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsDeEnable.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsDeEnable.setDescription("This object specifies whether DE bit of Frame Relay frames can be modified. DE bit can be modified if the value of this object is true(1). This is a network wide parameter.")
_ParSysParmsFrStandard_Type = TruthValue
_ParSysParmsFrStandard_Object = MibScalar
parSysParmsFrStandard = _ParSysParmsFrStandard_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 10),
    _ParSysParmsFrStandard_Type()
)
parSysParmsFrStandard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsFrStandard.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsFrStandard.setDescription("This object specifies whether standard Frame Relay parameters,Be and Bc, are to be used. If the value of this object is true(1), standard parameters are used. This is a network wide parameter.")


class _ParSysParmsDrtDelay_Type(TruthValue):
    """Custom type parSysParmsDrtDelay based on TruthValue"""
    defaultValue = 1


_ParSysParmsDrtDelay_Type.__name__ = "TruthValue"
_ParSysParmsDrtDelay_Object = MibScalar
parSysParmsDrtDelay = _ParSysParmsDrtDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 11),
    _ParSysParmsDrtDelay_Type()
)
parSysParmsDrtDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parSysParmsDrtDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsDrtDelay.setDescription("This object specifies whether Deroute Delay feature is enabled. If the value of this object is true(1), the feature is enabled. This is a network wide parameter.")


class _ParSysParmsInvLogAlarmThres_Type(Integer32):
    """Custom type parSysParmsInvLogAlarmThres based on Integer32"""
    defaultValue = 0


_ParSysParmsInvLogAlarmThres_Type.__name__ = "Integer32"
_ParSysParmsInvLogAlarmThres_Object = MibScalar
parSysParmsInvLogAlarmThres = _ParSysParmsInvLogAlarmThres_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 12),
    _ParSysParmsInvLogAlarmThres_Type()
)
parSysParmsInvLogAlarmThres.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsInvLogAlarmThres.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsInvLogAlarmThres.setDescription("This object specifies the threshold for invalid login attempts before triggering an alarm. If the value of this object is zero, this feature is disabled. This is a network wide parameter.")
_ParSysParmsMaxCdpVDelay_Type = Integer32
_ParSysParmsMaxCdpVDelay_Object = MibScalar
parSysParmsMaxCdpVDelay = _ParSysParmsMaxCdpVDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 13),
    _ParSysParmsMaxCdpVDelay_Type()
)
parSysParmsMaxCdpVDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpVDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpVDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpVDelay.setDescription("This object specifies the maximum network delay for CDP to CDP voice connection with VAD enabled in milli-seconds. This is a network wide parameter.")
_ParSysParmsMaxCdpCDelay_Type = Integer32
_ParSysParmsMaxCdpCDelay_Object = MibScalar
parSysParmsMaxCdpCDelay = _ParSysParmsMaxCdpCDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 14),
    _ParSysParmsMaxCdpCDelay_Type()
)
parSysParmsMaxCdpCDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpCDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpCDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpCDelay.setDescription("This object specifies the maximum network delay for CDP to CDP ADPCM compressed voice connection with VAD enabled. This is a network wide parameter.")
_ParSysParmsMaxCdpDDelay_Type = Integer32
_ParSysParmsMaxCdpDDelay_Object = MibScalar
parSysParmsMaxCdpDDelay = _ParSysParmsMaxCdpDDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 15),
    _ParSysParmsMaxCdpDDelay_Type()
)
parSysParmsMaxCdpDDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpDDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpDDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpDDelay.setDescription("This object specifies the maximum network delay for CDP to CDP data connection. This is a network wide parameter.")
_ParSysParmsMaxCdpADelay_Type = Integer32
_ParSysParmsMaxCdpADelay_Object = MibScalar
parSysParmsMaxCdpADelay = _ParSysParmsMaxCdpADelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 16),
    _ParSysParmsMaxCdpADelay_Type()
)
parSysParmsMaxCdpADelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpADelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpADelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpADelay.setDescription("This object specifies the maximum network delay for CDP to CDP ADPCM compressed voice connection. This is a network wide parameter.")
_ParSysParmsMaxCdpHsdDelay_Type = Integer32
_ParSysParmsMaxCdpHsdDelay_Object = MibScalar
parSysParmsMaxCdpHsdDelay = _ParSysParmsMaxCdpHsdDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 17),
    _ParSysParmsMaxCdpHsdDelay_Type()
)
parSysParmsMaxCdpHsdDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpHsdDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpHsdDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxCdpHsdDelay.setDescription("This object specifies the maximum network delay for CDP to CDP High Speed data connection. This is a network wide parameter.")
_ParSysParmsMaxIpcdpVDelay_Type = Integer32
_ParSysParmsMaxIpcdpVDelay_Object = MibScalar
parSysParmsMaxIpcdpVDelay = _ParSysParmsMaxIpcdpVDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 18),
    _ParSysParmsMaxIpcdpVDelay_Type()
)
parSysParmsMaxIpcdpVDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpVDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpVDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpVDelay.setDescription("This object specifies the maximum local delay for CDP to CDP voice connection with VAD enabled. This is a network wide parameter.")
_ParSysParmsMaxIpcdpCDelay_Type = Integer32
_ParSysParmsMaxIpcdpCDelay_Object = MibScalar
parSysParmsMaxIpcdpCDelay = _ParSysParmsMaxIpcdpCDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 19),
    _ParSysParmsMaxIpcdpCDelay_Type()
)
parSysParmsMaxIpcdpCDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpCDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpCDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpCDelay.setDescription("This object specifies the maximum local delay for CDP to CDP ADPCM compressed voice connection with VAD enabled. This is a network wide parameter.")
_ParSysParmsMaxIpcdpDDelay_Type = Integer32
_ParSysParmsMaxIpcdpDDelay_Object = MibScalar
parSysParmsMaxIpcdpDDelay = _ParSysParmsMaxIpcdpDDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 20),
    _ParSysParmsMaxIpcdpDDelay_Type()
)
parSysParmsMaxIpcdpDDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpDDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpDDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpDDelay.setDescription("This object specifies the maximum local delay for CDP to CDP data connection. This is a network wide parameter.")
_ParSysParmsMaxIpcdpADelay_Type = Integer32
_ParSysParmsMaxIpcdpADelay_Object = MibScalar
parSysParmsMaxIpcdpADelay = _ParSysParmsMaxIpcdpADelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 21),
    _ParSysParmsMaxIpcdpADelay_Type()
)
parSysParmsMaxIpcdpADelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpADelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpADelay.setDescription("This object specifies the maximum local delay for CDP to CDP ADPCM compressed voice connection. This is a network wide parameter.")
_ParSysParmsMaxIpcdpHsdDelay_Type = Integer32
_ParSysParmsMaxIpcdpHsdDelay_Object = MibScalar
parSysParmsMaxIpcdpHsdDelay = _ParSysParmsMaxIpcdpHsdDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 22),
    _ParSysParmsMaxIpcdpHsdDelay_Type()
)
parSysParmsMaxIpcdpHsdDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpHsdDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxIpcdpHsdDelay.setDescription("This object specifies the maximum local delay for CDP to CDP High Speed data connection. This is a network wide parameter.")
_ParSysParmsMaxIphsdDelay_Type = Integer32
_ParSysParmsMaxIphsdDelay_Object = MibScalar
parSysParmsMaxIphsdDelay = _ParSysParmsMaxIphsdDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 23),
    _ParSysParmsMaxIphsdDelay_Type()
)
parSysParmsMaxIphsdDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsMaxIphsdDelay.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsMaxIphsdDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parSysParmsMaxIphsdDelay.setDescription("This object specifies the maximum local delay for High Speed data connection. This is a network wide parameter.")
_ParSysParmsFpdDeJitter_Type = Integer32
_ParSysParmsFpdDeJitter_Object = MibScalar
parSysParmsFpdDeJitter = _ParSysParmsFpdDeJitter_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 6, 24),
    _ParSysParmsFpdDeJitter_Type()
)
parSysParmsFpdDeJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    parSysParmsFpdDeJitter.setStatus("current")
if mibBuilder.loadTexts:
    parSysParmsFpdDeJitter.setDescription("This object specifies the jitter delay for Fast Pad. This is a network wide parameter.")
_ParNetworkingParms_ObjectIdentity = ObjectIdentity
parNetworkingParms = _ParNetworkingParms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7)
)


class _ParNetParmCondInitialStgr_Type(Integer32):
    """Custom type parNetParmCondInitialStgr based on Integer32"""
    defaultValue = 5000


_ParNetParmCondInitialStgr_Type.__name__ = "Integer32"
_ParNetParmCondInitialStgr_Object = MibScalar
parNetParmCondInitialStgr = _ParNetParmCondInitialStgr_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 1),
    _ParNetParmCondInitialStgr_Type()
)
parNetParmCondInitialStgr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCondInitialStgr.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCondInitialStgr.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parNetParmCondInitialStgr.setDescription("This object specifies the initial pause time (in milliseconds) per new node added on addition of node(s) in the network before initiating conditional updates.")


class _ParNetParmCondPerNodeInterval_Type(Integer32):
    """Custom type parNetParmCondPerNodeInterval based on Integer32"""
    defaultValue = 30000


_ParNetParmCondPerNodeInterval_Type.__name__ = "Integer32"
_ParNetParmCondPerNodeInterval_Object = MibScalar
parNetParmCondPerNodeInterval = _ParNetParmCondPerNodeInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 2),
    _ParNetParmCondPerNodeInterval_Type()
)
parNetParmCondPerNodeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCondPerNodeInterval.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCondPerNodeInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parNetParmCondPerNodeInterval.setDescription("This object specifies the minimum interval (in milliseconds) between sending of conditional updates to any two nodes.")


class _ParNetParmCbDelay_Type(Integer32):
    """Custom type parNetParmCbDelay based on Integer32"""
    defaultValue = 30000


_ParNetParmCbDelay_Type.__name__ = "Integer32"
_ParNetParmCbDelay_Object = MibScalar
parNetParmCbDelay = _ParNetParmCbDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 3),
    _ParNetParmCbDelay_Type()
)
parNetParmCbDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCbDelay.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCbDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parNetParmCbDelay.setDescription("This object specifies the minimum interval (in milliseconds) between initiating comm break tests between any two nodes.")


class _ParNetParmCbOffset_Type(Integer32):
    """Custom type parNetParmCbOffset based on Integer32"""
    defaultValue = 10


_ParNetParmCbOffset_Type.__name__ = "Integer32"
_ParNetParmCbOffset_Object = MibScalar
parNetParmCbOffset = _ParNetParmCbOffset_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 4),
    _ParNetParmCbOffset_Type()
)
parNetParmCbOffset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCbOffset.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCbOffset.setDescription("Offset for CB.")


class _ParNetParmMsgTimeout_Type(Integer32):
    """Custom type parNetParmMsgTimeout based on Integer32"""
    defaultValue = 1700


_ParNetParmMsgTimeout_Type.__name__ = "Integer32"
_ParNetParmMsgTimeout_Object = MibScalar
parNetParmMsgTimeout = _ParNetParmMsgTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 5),
    _ParNetParmMsgTimeout_Type()
)
parNetParmMsgTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmMsgTimeout.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmMsgTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parNetParmMsgTimeout.setDescription("This object specifies the timeout (in milliseconds) for acknowledgment for control plane message sent to another node.")


class _ParNetParmMsgMaxTimeout_Type(Integer32):
    """Custom type parNetParmMsgMaxTimeout based on Integer32"""
    defaultValue = 7


_ParNetParmMsgMaxTimeout_Type.__name__ = "Integer32"
_ParNetParmMsgMaxTimeout_Object = MibScalar
parNetParmMsgMaxTimeout = _ParNetParmMsgMaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 6),
    _ParNetParmMsgMaxTimeout_Type()
)
parNetParmMsgMaxTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmMsgMaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmMsgMaxTimeout.setDescription("This object specifies the maximum number of times a network handler timeout waiting for acknowledgment for control plane message sent to another node reachable through all terrestrial trunks.")


class _ParNetParmMsgMaxTimeoutSat_Type(Integer32):
    """Custom type parNetParmMsgMaxTimeoutSat based on Integer32"""
    defaultValue = 6


_ParNetParmMsgMaxTimeoutSat_Type.__name__ = "Integer32"
_ParNetParmMsgMaxTimeoutSat_Object = MibScalar
parNetParmMsgMaxTimeoutSat = _ParNetParmMsgMaxTimeoutSat_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 7),
    _ParNetParmMsgMaxTimeoutSat_Type()
)
parNetParmMsgMaxTimeoutSat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmMsgMaxTimeoutSat.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmMsgMaxTimeoutSat.setDescription("This object specifies the maximum number of times a network handler timeout waiting for acknowledgment for control plane message sent to another node reachable through all satellite trunks.")


class _ParNetParmBlindMaxTimeout_Type(Integer32):
    """Custom type parNetParmBlindMaxTimeout based on Integer32"""
    defaultValue = 4


_ParNetParmBlindMaxTimeout_Type.__name__ = "Integer32"
_ParNetParmBlindMaxTimeout_Object = MibScalar
parNetParmBlindMaxTimeout = _ParNetParmBlindMaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 8),
    _ParNetParmBlindMaxTimeout_Type()
)
parNetParmBlindMaxTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmBlindMaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmBlindMaxTimeout.setDescription("This object specifies the maximum number of times a network handler timeout waiting for acknowledgment for control plane blind message sent to another node.")


class _ParNetParmCbMaxTimeout_Type(Integer32):
    """Custom type parNetParmCbMaxTimeout based on Integer32"""
    defaultValue = 5


_ParNetParmCbMaxTimeout_Type.__name__ = "Integer32"
_ParNetParmCbMaxTimeout_Object = MibScalar
parNetParmCbMaxTimeout = _ParNetParmCbMaxTimeout_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 9),
    _ParNetParmCbMaxTimeout_Type()
)
parNetParmCbMaxTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCbMaxTimeout.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCbMaxTimeout.setDescription("This object specifies the maximum number of times a network handler timeout waiting for acknowledgment for comm break test message sent to another node.")


class _ParNetParmCfTestInterval_Type(Integer32):
    """Custom type parNetParmCfTestInterval based on Integer32"""
    defaultValue = 10000


_ParNetParmCfTestInterval_Type.__name__ = "Integer32"
_ParNetParmCfTestInterval_Object = MibScalar
parNetParmCfTestInterval = _ParNetParmCfTestInterval_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 10),
    _ParNetParmCfTestInterval_Type()
)
parNetParmCfTestInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCfTestInterval.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCfTestInterval.setDescription("This object specifies the minimum time interval between the comm fail tests for a trunk.")


class _ParNetParmCfTestMultiplier_Type(Integer32):
    """Custom type parNetParmCfTestMultiplier based on Integer32"""
    defaultValue = 3


_ParNetParmCfTestMultiplier_Type.__name__ = "Integer32"
_ParNetParmCfTestMultiplier_Object = MibScalar
parNetParmCfTestMultiplier = _ParNetParmCfTestMultiplier_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 11),
    _ParNetParmCfTestMultiplier_Type()
)
parNetParmCfTestMultiplier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCfTestMultiplier.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCfTestMultiplier.setDescription("This object specifies the multiplier for the comm fail test interval for good trunks, that is, trunks not in comm fail.")


class _ParNetParmNetwWindowSz_Type(Integer32):
    """Custom type parNetParmNetwWindowSz based on Integer32"""
    defaultValue = 1


_ParNetParmNetwWindowSz_Type.__name__ = "Integer32"
_ParNetParmNetwWindowSz_Object = MibScalar
parNetParmNetwWindowSz = _ParNetParmNetwWindowSz_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 12),
    _ParNetParmNetwWindowSz_Type()
)
parNetParmNetwWindowSz.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmNetwWindowSz.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmNetwWindowSz.setDescription("This object specifies the window size for the network handler for messages to any node. That is, the number of messages that the network handler can send simultaneous to a node without receiving the acknowledgment for them.")


class _ParNetParmNetwLetWait_Type(Integer32):
    """Custom type parNetParmNetwLetWait based on Integer32"""
    defaultValue = 50


_ParNetParmNetwLetWait_Type.__name__ = "Integer32"
_ParNetParmNetwLetWait_Object = MibScalar
parNetParmNetwLetWait = _ParNetParmNetwLetWait_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 13),
    _ParNetParmNetwLetWait_Type()
)
parNetParmNetwLetWait.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmNetwLetWait.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmNetwLetWait.setUnits("milliseconds")
if mibBuilder.loadTexts:
    parNetParmNetwLetWait.setDescription("This object specifies the maximum interval (in milliseconds) network handler waits for the letter (message) from the processes running on its nodes before checking the received cells.")


class _ParNetParmCfDelay_Type(Integer32):
    """Custom type parNetParmCfDelay based on Integer32"""
    defaultValue = 60


_ParNetParmCfDelay_Type.__name__ = "Integer32"
_ParNetParmCfDelay_Object = MibScalar
parNetParmCfDelay = _ParNetParmCfDelay_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 14),
    _ParNetParmCfDelay_Type()
)
parNetParmCfDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmCfDelay.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmCfDelay.setDescription("TBD (in milliseconds).")


class _ParNetParmHighTxRate_Type(Integer32):
    """Custom type parNetParmHighTxRate based on Integer32"""
    defaultValue = 2500


_ParNetParmHighTxRate_Type.__name__ = "Integer32"
_ParNetParmHighTxRate_Object = MibScalar
parNetParmHighTxRate = _ParNetParmHighTxRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 15),
    _ParNetParmHighTxRate_Type()
)
parNetParmHighTxRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmHighTxRate.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmHighTxRate.setDescription("This object specifies the rate (in fast packets per second) at which the network handler sends control plane message cells to high performance nodes (High performance node are BPX and MGX).")


class _ParNetParmLowTxRate_Type(Integer32):
    """Custom type parNetParmLowTxRate based on Integer32"""
    defaultValue = 500


_ParNetParmLowTxRate_Type.__name__ = "Integer32"
_ParNetParmLowTxRate_Object = MibScalar
parNetParmLowTxRate = _ParNetParmLowTxRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 16),
    _ParNetParmLowTxRate_Type()
)
parNetParmLowTxRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmLowTxRate.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmLowTxRate.setDescription("This object specifies the rate (in fast packets per second) at which the network handler sends control plane message cells to low capacity nodes (Low capacity node are IPX and IGX).")


class _ParNetParmMaxNodeBlks_Type(Integer32):
    """Custom type parNetParmMaxNodeBlks based on Integer32"""
    defaultValue = 3000


_ParNetParmMaxNodeBlks_Type.__name__ = "Integer32"
_ParNetParmMaxNodeBlks_Object = MibScalar
parNetParmMaxNodeBlks = _ParNetParmMaxNodeBlks_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 17),
    _ParNetParmMaxNodeBlks_Type()
)
parNetParmMaxNodeBlks.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmMaxNodeBlks.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmMaxNodeBlks.setDescription("This object specifies the maximum number of blocks of size 256 bytes, that should be queued up for transmission to a node.")


class _ParNetParmTopoMsgSegSz_Type(Integer32):
    """Custom type parNetParmTopoMsgSegSz based on Integer32"""
    defaultValue = 3570


_ParNetParmTopoMsgSegSz_Type.__name__ = "Integer32"
_ParNetParmTopoMsgSegSz_Object = MibScalar
parNetParmTopoMsgSegSz = _ParNetParmTopoMsgSegSz_Object(
    (1, 3, 6, 1, 4, 1, 351, 130, 5, 7, 18),
    _ParNetParmTopoMsgSegSz_Type()
)
parNetParmTopoMsgSegSz.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    parNetParmTopoMsgSegSz.setStatus("current")
if mibBuilder.loadTexts:
    parNetParmTopoMsgSegSz.setUnits("bytes")
if mibBuilder.loadTexts:
    parNetParmTopoMsgSegSz.setDescription("This object specifies the maximum size (in bytes) of the segment into which the topology message, sent during network join, is divided.")
_CwParMIBConformance_ObjectIdentity = ObjectIdentity
cwParMIBConformance = _CwParMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2)
)
_CwParMIBGroups_ObjectIdentity = ObjectIdentity
cwParMIBGroups = _CwParMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1)
)
_CwParMIBCompliances_ObjectIdentity = ObjectIdentity
cwParMIBCompliances = _CwParMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 2)
)

# Managed Objects groups

cwParCmParamsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 1)
)
cwParCmParamsGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parCmParmsMaxRoutingBundle"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsRerouteTimer"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsResetTimer"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsDnUpPerPass"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsDnUpTimer"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsRrtErrsPerCycle"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsRrtCycleInterval"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsMaxRrtCycles"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsRrtPauseTime"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsMaxUpdates"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsRerouteGroups"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsMinRrGroupSize"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsRrGroupInc"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsCostBased"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsUseCache"),
        ("CISCO-WAN-PAR-MIB", "parCmParmsUseDelay"),
        ("CISCO-WAN-PAR-MIB", "parCmParmMaxViaCons"))
)
if mibBuilder.loadTexts:
    cwParCmParamsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParCmParamsGroup.setDescription("The collection of objects which are applicable for PAR connection management.")

cwParCmParamsUpdateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 2)
)
cwParCmParamsUpdateGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parMnUpdtInterval"),
        ("CISCO-WAN-PAR-MIB", "parMnUpdtNodesPerInt"),
        ("CISCO-WAN-PAR-MIB", "parMnUpdtBatchSend"))
)
if mibBuilder.loadTexts:
    cwParCmParamsUpdateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParCmParamsUpdateGroup.setDescription("The collection of objects which are applicable for PAR Connection Management parameters updates.")

cwParGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 3)
)
cwParGeneralGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parSwFuncAbrVsvd"),
        ("CISCO-WAN-PAR-MIB", "parSwFuncNodeType"),
        ("CISCO-WAN-PAR-MIB", "parOnOffBackgroundUpdt"),
        ("CISCO-WAN-PAR-MIB", "parOnOffDynamicBwAlloc"),
        ("CISCO-WAN-PAR-MIB", "parOnOffCmUpdts"),
        ("CISCO-WAN-PAR-MIB", "parOnOffRouting"),
        ("CISCO-WAN-PAR-MIB", "parOnOffCommFailTest"),
        ("CISCO-WAN-PAR-MIB", "parOnOffDrtDelay"),
        ("CISCO-WAN-PAR-MIB", "parOnOffRenumRec"),
        ("CISCO-WAN-PAR-MIB", "parOnOffCommBreak"))
)
if mibBuilder.loadTexts:
    cwParGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParGeneralGroup.setDescription("The collection of objects which are applicable for general PAR configuration.")

cwParSysParamsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 4)
)
cwParSysParamsGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parSysParmsTsPacketAge"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsConnFail"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsVcPollRate"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxVDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxCDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxDDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxADelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxHsdDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsDeEnable"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsFrStandard"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsDrtDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsInvLogAlarmThres"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxCdpVDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxCdpCDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxCdpDDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxCdpADelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxCdpHsdDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxIpcdpVDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxIpcdpCDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxIpcdpDDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxIpcdpADelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxIpcdpHsdDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsMaxIphsdDelay"),
        ("CISCO-WAN-PAR-MIB", "parSysParmsFpdDeJitter"))
)
if mibBuilder.loadTexts:
    cwParSysParamsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParSysParamsGroup.setDescription("The collection of objects which are applicable for PAR system parameters.")

cwParNetParamsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 5)
)
cwParNetParamsGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parNetParmCondInitialStgr"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCondPerNodeInterval"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCbDelay"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCbOffset"),
        ("CISCO-WAN-PAR-MIB", "parNetParmMsgTimeout"),
        ("CISCO-WAN-PAR-MIB", "parNetParmMsgMaxTimeout"),
        ("CISCO-WAN-PAR-MIB", "parNetParmMsgMaxTimeoutSat"),
        ("CISCO-WAN-PAR-MIB", "parNetParmBlindMaxTimeout"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCbMaxTimeout"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCfTestInterval"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCfTestMultiplier"),
        ("CISCO-WAN-PAR-MIB", "parNetParmNetwWindowSz"),
        ("CISCO-WAN-PAR-MIB", "parNetParmNetwLetWait"),
        ("CISCO-WAN-PAR-MIB", "parNetParmCfDelay"),
        ("CISCO-WAN-PAR-MIB", "parNetParmHighTxRate"),
        ("CISCO-WAN-PAR-MIB", "parNetParmLowTxRate"),
        ("CISCO-WAN-PAR-MIB", "parNetParmMaxNodeBlks"),
        ("CISCO-WAN-PAR-MIB", "parNetParmTopoMsgSegSz"))
)
if mibBuilder.loadTexts:
    cwParNetParamsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParNetParamsGroup.setDescription("The collection of objects which are applicable for parameters applicable network-wide.")

cwParNodeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 6)
)
cwParNodeGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parSnNodeId"),
        ("CISCO-WAN-PAR-MIB", "parSnNodeIP"),
        ("CISCO-WAN-PAR-MIB", "parSnNodeName"),
        ("CISCO-WAN-PAR-MIB", "parSnRevision"),
        ("CISCO-WAN-PAR-MIB", "parSnNodeAlarmStatus"),
        ("CISCO-WAN-PAR-MIB", "parSnNumberOfTrunks"))
)
if mibBuilder.loadTexts:
    cwParNodeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParNodeGroup.setDescription("The collection of objects which are applicable for node level configuration of auto route controller.")

cwParInterfaceConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 7)
)
cwParInterfaceConfGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parIfLogicalInterface"),
        ("CISCO-WAN-PAR-MIB", "parIfType"),
        ("CISCO-WAN-PAR-MIB", "parIfOperStatus"),
        ("CISCO-WAN-PAR-MIB", "parIfTxBw"),
        ("CISCO-WAN-PAR-MIB", "parIfRxBw"),
        ("CISCO-WAN-PAR-MIB", "parIfMaxConn"),
        ("CISCO-WAN-PAR-MIB", "parIfHiAddrMin"),
        ("CISCO-WAN-PAR-MIB", "parIfHiAddrMax"),
        ("CISCO-WAN-PAR-MIB", "parIfLoAddrMin"),
        ("CISCO-WAN-PAR-MIB", "parIfLoAddrMax"))
)
if mibBuilder.loadTexts:
    cwParInterfaceConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParInterfaceConfGroup.setDescription("The collection of objects which are used for configuring autoroute interfaces.")

cwParTrunkConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 8)
)
cwParTrunkConfGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parTrkId"),
        ("CISCO-WAN-PAR-MIB", "parTrkStatReserve"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgCcRestrict"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgLineType"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgPassSync"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgDerouteDelay"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassFst"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassFr"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassNts"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassTs"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassVoice"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassCbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassVbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgTrafficClassAbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgAdminStatus"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgRoutingCost"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgVpcConids"),
        ("CISCO-WAN-PAR-MIB", "parTrkCnfgVccConids"),
        ("CISCO-WAN-PAR-MIB", "parTrkLocalSlotNumber"),
        ("CISCO-WAN-PAR-MIB", "parTrkLocalPortNumber"),
        ("CISCO-WAN-PAR-MIB", "parTrkLocalVTrunkId"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteNodeId"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteTrunkId"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteSlotNumber"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemotePortNumber"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteVTrunkId"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteNodeIP"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteNodeType"),
        ("CISCO-WAN-PAR-MIB", "parTrkRemoteNodeName"),
        ("CISCO-WAN-PAR-MIB", "parTrkAlarmStatus"),
        ("CISCO-WAN-PAR-MIB", "parTrkAlarmType"),
        ("CISCO-WAN-PAR-MIB", "parTrkLineLoad"),
        ("CISCO-WAN-PAR-MIB", "parTrkBwCapacity"))
)
if mibBuilder.loadTexts:
    cwParTrunkConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParTrunkConfGroup.setDescription("The collection of objects which are used for configuring trunks in portable autoroute.")

cwParTrunkLoadConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 9)
)
cwParTrunkLoadConfGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedCbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedCbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedVbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedVbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedAbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedAbr"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedNts"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedNts"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedTs"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedTs"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedVoice"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedVoice"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedBdataA"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedBdataA"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadXmtUsedBdataB"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadRcvUsedBdataB"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadVccConidsUsed"),
        ("CISCO-WAN-PAR-MIB", "parTrkLoadVpcConidsUsed"))
)
if mibBuilder.loadTexts:
    cwParTrunkLoadConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParTrunkLoadConfGroup.setDescription("The collection of objects which are used for configuring trunks in portable autoroute.")

cwParConnConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 10)
)
cwParConnConfGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parConnLocalSlot"),
        ("CISCO-WAN-PAR-MIB", "parConnLocalPort"),
        ("CISCO-WAN-PAR-MIB", "parConnLocalVpi"),
        ("CISCO-WAN-PAR-MIB", "parConnLocalVci"),
        ("CISCO-WAN-PAR-MIB", "parConnMasterShip"),
        ("CISCO-WAN-PAR-MIB", "parConnLocalVcIndx"),
        ("CISCO-WAN-PAR-MIB", "parConnLocalEndpt"),
        ("CISCO-WAN-PAR-MIB", "parConnRemoteNodeName"),
        ("CISCO-WAN-PAR-MIB", "parConnRemoteSlot"),
        ("CISCO-WAN-PAR-MIB", "parConnRemotePort"),
        ("CISCO-WAN-PAR-MIB", "parConnRemoteVpi"),
        ("CISCO-WAN-PAR-MIB", "parConnRemoteVci"),
        ("CISCO-WAN-PAR-MIB", "parConnRemoteVcIndx"),
        ("CISCO-WAN-PAR-MIB", "parConnRemoteEndpt"),
        ("CISCO-WAN-PAR-MIB", "parConnOperStatus"),
        ("CISCO-WAN-PAR-MIB", "parConnAdminStatus"),
        ("CISCO-WAN-PAR-MIB", "parConnRoute"),
        ("CISCO-WAN-PAR-MIB", "parPrefRoute"),
        ("CISCO-WAN-PAR-MIB", "parConnFailRsn"),
        ("CISCO-WAN-PAR-MIB", "parRrtFailRsn"),
        ("CISCO-WAN-PAR-MIB", "parConnRstrTyp"),
        ("CISCO-WAN-PAR-MIB", "parConnRstrZcs"),
        ("CISCO-WAN-PAR-MIB", "parConnCos"))
)
if mibBuilder.loadTexts:
    cwParConnConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParConnConfGroup.setDescription("The collection of objects which are used for configuring trunks in portable autoroute.")

cwParClockConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 1, 11)
)
cwParClockConfGroup.setObjects(
      *(("CISCO-WAN-PAR-MIB", "parClockIndex"),
        ("CISCO-WAN-PAR-MIB", "parClockType"),
        ("CISCO-WAN-PAR-MIB", "parClockCurSource"),
        ("CISCO-WAN-PAR-MIB", "parClockSource"),
        ("CISCO-WAN-PAR-MIB", "parClockSourceId"),
        ("CISCO-WAN-PAR-MIB", "parClockPath"))
)
if mibBuilder.loadTexts:
    cwParClockConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwParClockConfGroup.setDescription("The collection of objects which are used for configuring trunks in portable autoroute.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwParCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 63, 2, 2, 1)
)
cwParCompliance.setObjects(
      *(("CISCO-WAN-PAR-MIB", "cwParCmParamsGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParCmParamsUpdateGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParGeneralGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParSysParamsGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParNetParamsGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParNodeGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParInterfaceConfGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParTrunkConfGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParTrunkLoadConfGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParConnConfGroup"),
        ("CISCO-WAN-PAR-MIB", "cwParClockConfGroup"))
)
if mibBuilder.loadTexts:
    cwParCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwParCompliance.setDescription("The compliance statement for objects related to AutoRoute MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-PAR-MIB",
    **{"parSelfNode": parSelfNode,
       "parSnNodeId": parSnNodeId,
       "parSnNodeIP": parSnNodeIP,
       "parSnNodeName": parSnNodeName,
       "parSnRevision": parSnRevision,
       "parSnNodeAlarmStatus": parSnNodeAlarmStatus,
       "parSnNumberOfTrunks": parSnNumberOfTrunks,
       "parInterfaces": parInterfaces,
       "parIfTable": parIfTable,
       "parIfEntry": parIfEntry,
       "parIfLogicalInterface": parIfLogicalInterface,
       "parIfType": parIfType,
       "parIfOperStatus": parIfOperStatus,
       "parIfTxBw": parIfTxBw,
       "parIfRxBw": parIfRxBw,
       "parIfMaxConn": parIfMaxConn,
       "parIfHiAddrMin": parIfHiAddrMin,
       "parIfHiAddrMax": parIfHiAddrMax,
       "parIfLoAddrMin": parIfLoAddrMin,
       "parIfLoAddrMax": parIfLoAddrMax,
       "parTrkTable": parTrkTable,
       "parTrkEntry": parTrkEntry,
       "parTrkId": parTrkId,
       "parTrkStatReserve": parTrkStatReserve,
       "parTrkCnfgCcRestrict": parTrkCnfgCcRestrict,
       "parTrkCnfgLineType": parTrkCnfgLineType,
       "parTrkCnfgPassSync": parTrkCnfgPassSync,
       "parTrkCnfgDerouteDelay": parTrkCnfgDerouteDelay,
       "parTrkCnfgTrafficClassFst": parTrkCnfgTrafficClassFst,
       "parTrkCnfgTrafficClassFr": parTrkCnfgTrafficClassFr,
       "parTrkCnfgTrafficClassNts": parTrkCnfgTrafficClassNts,
       "parTrkCnfgTrafficClassTs": parTrkCnfgTrafficClassTs,
       "parTrkCnfgTrafficClassVoice": parTrkCnfgTrafficClassVoice,
       "parTrkCnfgTrafficClassCbr": parTrkCnfgTrafficClassCbr,
       "parTrkCnfgTrafficClassVbr": parTrkCnfgTrafficClassVbr,
       "parTrkCnfgTrafficClassAbr": parTrkCnfgTrafficClassAbr,
       "parTrkCnfgAdminStatus": parTrkCnfgAdminStatus,
       "parTrkCnfgRoutingCost": parTrkCnfgRoutingCost,
       "parTrkCnfgVccConids": parTrkCnfgVccConids,
       "parTrkCnfgVpcConids": parTrkCnfgVpcConids,
       "parTrkLocalSlotNumber": parTrkLocalSlotNumber,
       "parTrkLocalPortNumber": parTrkLocalPortNumber,
       "parTrkLocalVTrunkId": parTrkLocalVTrunkId,
       "parTrkRemoteNodeId": parTrkRemoteNodeId,
       "parTrkRemoteTrunkId": parTrkRemoteTrunkId,
       "parTrkRemoteSlotNumber": parTrkRemoteSlotNumber,
       "parTrkRemotePortNumber": parTrkRemotePortNumber,
       "parTrkRemoteVTrunkId": parTrkRemoteVTrunkId,
       "parTrkRemoteNodeIP": parTrkRemoteNodeIP,
       "parTrkRemoteNodeType": parTrkRemoteNodeType,
       "parTrkRemoteNodeName": parTrkRemoteNodeName,
       "parTrkAlarmStatus": parTrkAlarmStatus,
       "parTrkAlarmType": parTrkAlarmType,
       "parTrkBwCapacity": parTrkBwCapacity,
       "parTrkLineLoad": parTrkLineLoad,
       "parTrkLoadTable": parTrkLoadTable,
       "parTrkLoadEntry": parTrkLoadEntry,
       "parTrkLoadXmtUsedCbr": parTrkLoadXmtUsedCbr,
       "parTrkLoadRcvUsedCbr": parTrkLoadRcvUsedCbr,
       "parTrkLoadXmtUsedVbr": parTrkLoadXmtUsedVbr,
       "parTrkLoadRcvUsedVbr": parTrkLoadRcvUsedVbr,
       "parTrkLoadXmtUsedAbr": parTrkLoadXmtUsedAbr,
       "parTrkLoadRcvUsedAbr": parTrkLoadRcvUsedAbr,
       "parTrkLoadXmtUsedNts": parTrkLoadXmtUsedNts,
       "parTrkLoadRcvUsedNts": parTrkLoadRcvUsedNts,
       "parTrkLoadXmtUsedTs": parTrkLoadXmtUsedTs,
       "parTrkLoadRcvUsedTs": parTrkLoadRcvUsedTs,
       "parTrkLoadXmtUsedVoice": parTrkLoadXmtUsedVoice,
       "parTrkLoadRcvUsedVoice": parTrkLoadRcvUsedVoice,
       "parTrkLoadXmtUsedBdataA": parTrkLoadXmtUsedBdataA,
       "parTrkLoadRcvUsedBdataA": parTrkLoadRcvUsedBdataA,
       "parTrkLoadXmtUsedBdataB": parTrkLoadXmtUsedBdataB,
       "parTrkLoadRcvUsedBdataB": parTrkLoadRcvUsedBdataB,
       "parTrkLoadVccConidsUsed": parTrkLoadVccConidsUsed,
       "parTrkLoadVpcConidsUsed": parTrkLoadVpcConidsUsed,
       "parConnection": parConnection,
       "parConnectionTable": parConnectionTable,
       "parConnectionEntry": parConnectionEntry,
       "parConnLocalSlot": parConnLocalSlot,
       "parConnLocalPort": parConnLocalPort,
       "parConnLocalVpi": parConnLocalVpi,
       "parConnLocalVci": parConnLocalVci,
       "parConnMasterShip": parConnMasterShip,
       "parConnLocalVcIndx": parConnLocalVcIndx,
       "parConnLocalEndpt": parConnLocalEndpt,
       "parConnRemoteNodeName": parConnRemoteNodeName,
       "parConnRemoteSlot": parConnRemoteSlot,
       "parConnRemotePort": parConnRemotePort,
       "parConnRemoteVpi": parConnRemoteVpi,
       "parConnRemoteVci": parConnRemoteVci,
       "parConnRemoteVcIndx": parConnRemoteVcIndx,
       "parConnOperStatus": parConnOperStatus,
       "parConnAdminStatus": parConnAdminStatus,
       "parConnRoute": parConnRoute,
       "parConnRemoteEndpt": parConnRemoteEndpt,
       "parPrefRoute": parPrefRoute,
       "parConnFailRsn": parConnFailRsn,
       "parRrtFailRsn": parRrtFailRsn,
       "parConnRstrTyp": parConnRstrTyp,
       "parConnRstrZcs": parConnRstrZcs,
       "parConnCos": parConnCos,
       "parNetworkClock": parNetworkClock,
       "parClockTable": parClockTable,
       "parClockEntry": parClockEntry,
       "parClockIndex": parClockIndex,
       "parClockType": parClockType,
       "parClockSource": parClockSource,
       "parClockCurSource": parClockCurSource,
       "parClockSourceId": parClockSourceId,
       "parClockPath": parClockPath,
       "parConfigParms": parConfigParms,
       "parVsiConfigParms": parVsiConfigParms,
       "parCmParms": parCmParms,
       "parCmParmsMaxRoutingBundle": parCmParmsMaxRoutingBundle,
       "parCmParmsRerouteTimer": parCmParmsRerouteTimer,
       "parCmParmsResetTimer": parCmParmsResetTimer,
       "parCmParmsDnUpPerPass": parCmParmsDnUpPerPass,
       "parCmParmsDnUpTimer": parCmParmsDnUpTimer,
       "parCmParmsRrtErrsPerCycle": parCmParmsRrtErrsPerCycle,
       "parCmParmsRrtCycleInterval": parCmParmsRrtCycleInterval,
       "parCmParmsMaxRrtCycles": parCmParmsMaxRrtCycles,
       "parCmParmsRrtPauseTime": parCmParmsRrtPauseTime,
       "parCmParmsMaxUpdates": parCmParmsMaxUpdates,
       "parCmParmsRerouteGroups": parCmParmsRerouteGroups,
       "parCmParmsMinRrGroupSize": parCmParmsMinRrGroupSize,
       "parCmParmsRrGroupInc": parCmParmsRrGroupInc,
       "parCmParmsCostBased": parCmParmsCostBased,
       "parCmParmsUseCache": parCmParmsUseCache,
       "parCmParmsUseDelay": parCmParmsUseDelay,
       "parCmParmMaxViaCons": parCmParmMaxViaCons,
       "parMnUpdt": parMnUpdt,
       "parMnUpdtInterval": parMnUpdtInterval,
       "parMnUpdtNodesPerInt": parMnUpdtNodesPerInt,
       "parMnUpdtBatchSend": parMnUpdtBatchSend,
       "parSwFunc": parSwFunc,
       "parSwFuncAbrVsvd": parSwFuncAbrVsvd,
       "parSwFuncNodeType": parSwFuncNodeType,
       "parOnOff": parOnOff,
       "parOnOffBackgroundUpdt": parOnOffBackgroundUpdt,
       "parOnOffDynamicBwAlloc": parOnOffDynamicBwAlloc,
       "parOnOffCmUpdts": parOnOffCmUpdts,
       "parOnOffRouting": parOnOffRouting,
       "parOnOffCommFailTest": parOnOffCommFailTest,
       "parOnOffDrtDelay": parOnOffDrtDelay,
       "parOnOffRenumRec": parOnOffRenumRec,
       "parOnOffCommBreak": parOnOffCommBreak,
       "parSysParms": parSysParms,
       "parSysParmsTsPacketAge": parSysParmsTsPacketAge,
       "parSysParmsConnFail": parSysParmsConnFail,
       "parSysParmsVcPollRate": parSysParmsVcPollRate,
       "parSysParmsMaxVDelay": parSysParmsMaxVDelay,
       "parSysParmsMaxCDelay": parSysParmsMaxCDelay,
       "parSysParmsMaxDDelay": parSysParmsMaxDDelay,
       "parSysParmsMaxADelay": parSysParmsMaxADelay,
       "parSysParmsMaxHsdDelay": parSysParmsMaxHsdDelay,
       "parSysParmsDeEnable": parSysParmsDeEnable,
       "parSysParmsFrStandard": parSysParmsFrStandard,
       "parSysParmsDrtDelay": parSysParmsDrtDelay,
       "parSysParmsInvLogAlarmThres": parSysParmsInvLogAlarmThres,
       "parSysParmsMaxCdpVDelay": parSysParmsMaxCdpVDelay,
       "parSysParmsMaxCdpCDelay": parSysParmsMaxCdpCDelay,
       "parSysParmsMaxCdpDDelay": parSysParmsMaxCdpDDelay,
       "parSysParmsMaxCdpADelay": parSysParmsMaxCdpADelay,
       "parSysParmsMaxCdpHsdDelay": parSysParmsMaxCdpHsdDelay,
       "parSysParmsMaxIpcdpVDelay": parSysParmsMaxIpcdpVDelay,
       "parSysParmsMaxIpcdpCDelay": parSysParmsMaxIpcdpCDelay,
       "parSysParmsMaxIpcdpDDelay": parSysParmsMaxIpcdpDDelay,
       "parSysParmsMaxIpcdpADelay": parSysParmsMaxIpcdpADelay,
       "parSysParmsMaxIpcdpHsdDelay": parSysParmsMaxIpcdpHsdDelay,
       "parSysParmsMaxIphsdDelay": parSysParmsMaxIphsdDelay,
       "parSysParmsFpdDeJitter": parSysParmsFpdDeJitter,
       "parNetworkingParms": parNetworkingParms,
       "parNetParmCondInitialStgr": parNetParmCondInitialStgr,
       "parNetParmCondPerNodeInterval": parNetParmCondPerNodeInterval,
       "parNetParmCbDelay": parNetParmCbDelay,
       "parNetParmCbOffset": parNetParmCbOffset,
       "parNetParmMsgTimeout": parNetParmMsgTimeout,
       "parNetParmMsgMaxTimeout": parNetParmMsgMaxTimeout,
       "parNetParmMsgMaxTimeoutSat": parNetParmMsgMaxTimeoutSat,
       "parNetParmBlindMaxTimeout": parNetParmBlindMaxTimeout,
       "parNetParmCbMaxTimeout": parNetParmCbMaxTimeout,
       "parNetParmCfTestInterval": parNetParmCfTestInterval,
       "parNetParmCfTestMultiplier": parNetParmCfTestMultiplier,
       "parNetParmNetwWindowSz": parNetParmNetwWindowSz,
       "parNetParmNetwLetWait": parNetParmNetwLetWait,
       "parNetParmCfDelay": parNetParmCfDelay,
       "parNetParmHighTxRate": parNetParmHighTxRate,
       "parNetParmLowTxRate": parNetParmLowTxRate,
       "parNetParmMaxNodeBlks": parNetParmMaxNodeBlks,
       "parNetParmTopoMsgSegSz": parNetParmTopoMsgSegSz,
       "ciscoWanParMIB": ciscoWanParMIB,
       "cwParMIBConformance": cwParMIBConformance,
       "cwParMIBGroups": cwParMIBGroups,
       "cwParCmParamsGroup": cwParCmParamsGroup,
       "cwParCmParamsUpdateGroup": cwParCmParamsUpdateGroup,
       "cwParGeneralGroup": cwParGeneralGroup,
       "cwParSysParamsGroup": cwParSysParamsGroup,
       "cwParNetParamsGroup": cwParNetParamsGroup,
       "cwParNodeGroup": cwParNodeGroup,
       "cwParInterfaceConfGroup": cwParInterfaceConfGroup,
       "cwParTrunkConfGroup": cwParTrunkConfGroup,
       "cwParTrunkLoadConfGroup": cwParTrunkLoadConfGroup,
       "cwParConnConfGroup": cwParConnConfGroup,
       "cwParClockConfGroup": cwParClockConfGroup,
       "cwParMIBCompliances": cwParMIBCompliances,
       "cwParCompliance": cwParCompliance}
)

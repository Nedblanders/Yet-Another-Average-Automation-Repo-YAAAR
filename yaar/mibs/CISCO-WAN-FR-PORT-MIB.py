# SNMP MIB module (CISCO-WAN-FR-PORT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-FR-PORT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:28 2026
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

(frPort,
 frPortCnf,
 frPortCnt,
 frPortServiceQueGrp) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "frPort",
    "frPortCnf",
    "frPortCnt",
    "frPortServiceQueGrp")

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

ciscoWanFrPortMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 44)
)
if mibBuilder.loadTexts:
    ciscoWanFrPortMIB.setRevisions(
        ("2002-10-17 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanFrPortMIB.setLastUpdated("200210170000Z")
if mibBuilder.loadTexts:
    ciscoWanFrPortMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanFrPortMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanFrPortMIB.setDescription("The MIB module to create/configure frame relay ports/interfaces. This module contains tables related to frame relay port states and statistics. The frame relay logical port is referred to as 'frame relay port' in this mib. Terminologies Used: Channel : Generically refers to the user access channel across which frame relay data travels. This is also referred to use logical port/interface in this MIB. Within a given T1 or E1 physical line, a channel can be one of the following, depending on how the line is configured. Unchannelized : The Entire T1/E1 line is considered a channel, where: * The T1 line operates at the speed of 1.536 Mbps and is single channel consisting of 24 T1 time slots. * The E1 line operates at the speed of 1.984 Mbps and is single channel consisting of 31 T1 time slots. Channelized: The channel is any one of the N time slots within a given line, where: * The T1 line consists of any one or more channels. Each channel is any one of 24 time slots. * The E1 line consists of one or more channels. Each channel is any one of 31 time slots. Fractional: The T1/E1 channel is one of the following groupings of consecutively or nonconsecutively assigned time slots: * N T1 time slots(N*56/64Kbps where N=1-23 T1 Time slots per FT1 channel. * N E1 time slots(N*64Kbps where N=1-30 Time slots per E1: channel. SVC : Switched Virtual Circuits. SVCs allow access through a Frame Relay Network by setting up a path to the destination endpoints only when the need arises and tearing down the path when it is no longer needed. Refer ITU Q.933 and Q.922 FECN : Forward Explicit Congestion Notification A bit set by a frame relay network to notify an interface device(DTE) that congestion avoidance procedures should be initiated by the receiving device. BECN : Backward Explicit Congestion Notification A bit set by a frame relay network to notify an interface device(DTE) that congestion avoidance procedures should be initiated by the sending device. DE : Discard Eligibility A user-bit set indicating that a frame may be discarded in preference to other frames if congestion occurs, to maintain the committed quality of service within the network. Frames with the DE bit set are considered Be(Excess Burst Size)excess data. Unchannelized Service Modules: Following Service Modules does not support channelized interfaces(i.e supports only unchannelized). FRSM-VHS : FRSM-2T3/2E3, FRSM-HS2/HS2B, FRSM-T3B/E3B For following service modules, ifTable is supported: FRSM-12. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_FrPortCnfPortGrp_ObjectIdentity = ObjectIdentity
frPortCnfPortGrp = _FrPortCnfPortGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1)
)
_FrPortCnfPortGrpTable_Object = MibTable
frPortCnfPortGrpTable = _FrPortCnfPortGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    frPortCnfPortGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfPortGrpTable.setDescription("This table is used for creating/configuring Frame Relay Logical(referred to as frame relay port)Ports. Relation with ifTable: The modules in which ifTable is implemented, the creation of frame relay port in this table will cause an entry to be created in ifTable. The possible interfaces that are created in ifTable are identified by ifType = frameRelayService(44) and frForward(158). The deletion of an entry in this table causes the corresponding entry in ifTable to be deleted. ")
_FrPortCnfPortGrpEntry_Object = MibTableRow
frPortCnfPortGrpEntry = _FrPortCnfPortGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1)
)
frPortCnfPortGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-PORT-MIB", "portNum"),
)
if mibBuilder.loadTexts:
    frPortCnfPortGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCnfPortGrpEntry.setDescription("An entry in the frame relay port table.")


class _PortNum_Type(Integer32):
    """Custom type portNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PortNum_Type.__name__ = "Integer32"
_PortNum_Object = MibTableColumn
portNum = _PortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 1),
    _PortNum_Type()
)
portNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portNum.setStatus("current")
if mibBuilder.loadTexts:
    portNum.setReference("CISCO-MGX8800-IF-MAPPING-MIB.my to get the ifIndex value of a port even before it appears in ifTable.")
if mibBuilder.loadTexts:
    portNum.setDescription("This is the frame relay(logical) port number. For Service Modules, supporting ifTable, this must be the ifIndex value of the frame relay port. The port number value supported depends upon the following for each Service Module: - type(Channelized, Unchannelized, Fractional etc) of physical line and number of physical lines - Number of physical line supported - Limitations due to Service Module Hardware components. Port Number mapping is as follows: (NOTE: All the Supported Service Module information is not provided here). T1(channelized) : 24 Time Slots * Max #Lines Supported. Example: 8 Port Service Module - 1..192(24*8) E1(channelized) : 31 Time Slots * Max #Lines Supported. Example: 8 Port Service Module - 1..248(31*8) T3 Channelized : Example: 2CT3 Service Module: 1-256(Limited by hardware) Unchannelized VHS : Range is 1-2 (T3/E3/HS2/T3B/E3B/HS2B-HSSI) FRSM-HS2B-12IN1 : Range is 1-8 FRSM-12 : same as ifIndex value. With the above convention, Port Number mapping is as follows: T1 Service Module : Range is 1-192. E1 Service Module : Range is 1-248. 2CT3 Service Module : Range is 1-256 NOTE: For other Service Modules(Where ifTable is supported): This value for this object must be same as the ifIndex value for the frame relay port ifTable. The frame relay ports identified by ifType values frameRelayService(44) and frForward(158) are valid for this object. Since, Frame Relay Port table is used for creating entries in ifTable, it sounds odd to specify ifIndex value for this object, even before creating the ifTable entries!. The reason(s) for this is as follows: - There are tables in other frame relay mibs, which are indexed by auxiliary objects(objects which are both specified in the INDEX clause and columnar objects of the same row) whose value is supposed to be same as 'portNum'. These MIBs have been used earlier by NMS Applications for the other product lines(MGX8250, MGX8220 etc). - The same frame relay tables in used in other products has been decided to use in new products(for example MGX8850 with FRSM-12 Service Module). It is a requirement that ifTable must be supported in New Service Modules. If we use ifIndex value of the frame relay port (after creation) in other tables(FR Port Stats, FR R Resource Partition or FR Connection etc), and if ifIndex value is different than 'portNum', then it will break the NMS applications which have been using this MIB with the assumptions that 'portNum' and INDEXes(For example: frResPartPortNum, lmiCnfPortNum, etc) are same. To avoid this confusion, it is required that 'portNum' value must be same as 'ifIndex' of the frame relay port. ")


class _PortLineNum_Type(Integer32):
    """Custom type portLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PortLineNum_Type.__name__ = "Integer32"
_PortLineNum_Object = MibTableColumn
portLineNum = _PortLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 2),
    _PortLineNum_Type()
)
portLineNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portLineNum.setStatus("current")
if mibBuilder.loadTexts:
    portLineNum.setDescription("This object represents the physical line number on which the frame relay port need to be created. For Service Modules, supporting ifTable, this must be the ifIndex value of the physical line or logical interface. The ifIndex entries in ifTable applicable to this category are identified by ifType values of ds3(30), ds1(18).")


class _PortRowStatus_Type(Integer32):
    """Custom type portRowStatus based on Integer32"""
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


_PortRowStatus_Type.__name__ = "Integer32"
_PortRowStatus_Object = MibTableColumn
portRowStatus = _PortRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 3),
    _PortRowStatus_Type()
)
portRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    portRowStatus.setDescription("The value of this object is used for creating modifying or deleting frame relay ports. The possible values are : add(1) : Create frame relay port del(2) : Delete frame relay port mod(3) : Modify the frame relay port. This value is required to be set in Some Older Service Modules (FRSM-8T1/E1, FRSM-VHS, FRSM-HS2B etc) to modify the port parameters. In some service modules, when the port is successfully created(add(1)), this object is set internally to mod(3). The reason for this is, one can modify parameters of the port without requiring to go through an explicit mod(3) to modify the parameters.")


class _PortDs0ConfigBitMap_Type(Integer32):
    """Custom type portDs0ConfigBitMap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortDs0ConfigBitMap_Type.__name__ = "Integer32"
_PortDs0ConfigBitMap_Object = MibTableColumn
portDs0ConfigBitMap = _PortDs0ConfigBitMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 4),
    _PortDs0ConfigBitMap_Type()
)
portDs0ConfigBitMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portDs0ConfigBitMap.setStatus("current")
if mibBuilder.loadTexts:
    portDs0ConfigBitMap.setDescription("This respesents bit map of DS0s for a line/interface which are used to form this logical port. The Bit 0 represents DS0-1(First DS0 timeslot). This object is not applicable for unchannelized service modules. In case of unchannelized interfaces, this field carries the value of 'ffffff'h.")


class _PortDs0Speed_Type(Integer32):
    """Custom type portDs0Speed based on Integer32"""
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
        *(("speed56k", 1),
          ("speed64k", 2),
          ("unUsed", 3))
    )


_PortDs0Speed_Type.__name__ = "Integer32"
_PortDs0Speed_Object = MibTableColumn
portDs0Speed = _PortDs0Speed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 5),
    _PortDs0Speed_Type()
)
portDs0Speed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portDs0Speed.setStatus("current")
if mibBuilder.loadTexts:
    portDs0Speed.setDescription("The value of this object is used for configuring the port speed(or data rate) of Ds0 in frame relay port. speed56k(1) : set to 56k speed64k(2) : set to 64k unUsed(3) : Not applicable. This field is not applicable for unchannelized interfaces/ports. In case of unchannelized interfaces this object is set to 'unUsed' always. This object can be specified only during port creation.")


class _PortFlagsBetweenFrames_Type(Integer32):
    """Custom type portFlagsBetweenFrames based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_PortFlagsBetweenFrames_Type.__name__ = "Integer32"
_PortFlagsBetweenFrames_Object = MibTableColumn
portFlagsBetweenFrames = _PortFlagsBetweenFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 6),
    _PortFlagsBetweenFrames_Type()
)
portFlagsBetweenFrames.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portFlagsBetweenFrames.setStatus("current")
if mibBuilder.loadTexts:
    portFlagsBetweenFrames.setDescription("Number of flags transmitted between FR frames For FRSM12 card: Only the values 1 to 8 are supported. The mapping is as follows: MIB object value No. of HDLC flags inserted 1 1 2 2 3 4 4 8 5 16 6 32 7 64 8 128 This object can not be modified if there are any frame relay connections that are configured on the port.")


class _PortEqueueServiceRatio_Type(Integer32):
    """Custom type portEqueueServiceRatio based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_PortEqueueServiceRatio_Type.__name__ = "Integer32"
_PortEqueueServiceRatio_Object = MibTableColumn
portEqueueServiceRatio = _PortEqueueServiceRatio_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 7),
    _PortEqueueServiceRatio_Type()
)
portEqueueServiceRatio.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portEqueueServiceRatio.setStatus("current")
if mibBuilder.loadTexts:
    portEqueueServiceRatio.setDescription("Number of times queue 1 is serviced for every time queue 2 is serviced. The value 0 is supported only by FRSM-VHS. FRSM-VHS supports two different egress queue servicing algorithms depending on the Egress Qos Feature. if EgrQosFeature is ENABLED, Weighted Fair queueing algorithm will be used to select one queue out of 4 data queues and this object will be set to a default value of 0 in this case and this value cannot be modified by user. In case of EgrQosFeature being DISABLED, this object will be set to a default value of 1 and can be configured to user desired value. This value will be used to decide number of times High priority queue has to be serviced for every time low priority queue is serviced. For FRSM12 card: There is only one scheme of egress scheduling of COS queues within ports, which uses only two COS queues for user data. The scheduling scheme uses a pre-defined ratio to schedule these COS queues on a given port. This object will be used to decide number of times High priority queue has to be serviced for every time low priority queue is serviced.")
_PortSpeed_Type = Integer32
_PortSpeed_Object = MibTableColumn
portSpeed = _PortSpeed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 8),
    _PortSpeed_Type()
)
portSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSpeed.setStatus("current")
if mibBuilder.loadTexts:
    portSpeed.setUnits("kbps")
if mibBuilder.loadTexts:
    portSpeed.setDescription("The value of this object contains the Configured speed of port.")


class _PortAdmin_Type(Integer32):
    """Custom type portAdmin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("write-Only", 3))
    )


_PortAdmin_Type.__name__ = "Integer32"
_PortAdmin_Object = MibTableColumn
portAdmin = _PortAdmin_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 9),
    _PortAdmin_Type()
)
portAdmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portAdmin.setStatus("current")
if mibBuilder.loadTexts:
    portAdmin.setDescription("The value of this object is used for changing the desired state of the port. up(1) : Up the port;Admin up down(2) : Down the port;Admin down For Service Modules, supporting ifTable, this is equivalent to 'ifAdminStatus' object. The write-only is not supported in these cases.")


class _PortType_Type(Integer32):
    """Custom type portType based on Integer32"""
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
        *(("frame-relay", 1),
          ("frFUNI", 2),
          ("frame-forward", 3))
    )


_PortType_Type.__name__ = "Integer32"
_PortType_Object = MibTableColumn
portType = _PortType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 10),
    _PortType_Type()
)
portType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portType.setStatus("current")
if mibBuilder.loadTexts:
    portType.setDescription("The value of this object identifies the network interface for this frame relay port. The Possible values are: frame-relay(1) : Frame Relay Service Port frFUNI (2) : Frame based UNI Port. when a frame arrives from the FUNI interface the 2 byte FUNI header is removed and frame is segmented into ATM Cells by using AAL5. frame-forward(3): Frame Forward Port. In this case 2 byte Q.922 header is not assumed or interpreted. The signaling(LMI) parameters are not applicable for these ports. Relationship with ifTable: The service modules in which ifTable is implemented following side-effects will take place. For value frame-relay(1) an ifTable entry with ifType = frameRelayService(44) will be created. For value frame-forward(3) an ifTable entry with ifType = frForward(158) will be created. This object can not be modified after the port is created.")


class _PortSvcStatus_Type(Integer32):
    """Custom type portSvcStatus based on Integer32"""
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


_PortSvcStatus_Type.__name__ = "Integer32"
_PortSvcStatus_Object = MibTableColumn
portSvcStatus = _PortSvcStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 11),
    _PortSvcStatus_Type()
)
portSvcStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portSvcStatus.setStatus("current")
if mibBuilder.loadTexts:
    portSvcStatus.setDescription("The value of this object is used for enabling/disabling the SVC operation on a frame relay port. For FRSM12 card: Not Supported ")


class _PortSvcInUse_Type(Integer32):
    """Custom type portSvcInUse based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("not-use", 1),
          ("in-use", 2))
    )


_PortSvcInUse_Type.__name__ = "Integer32"
_PortSvcInUse_Object = MibTableColumn
portSvcInUse = _PortSvcInUse_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 12),
    _PortSvcInUse_Type()
)
portSvcInUse.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portSvcInUse.setStatus("current")
if mibBuilder.loadTexts:
    portSvcInUse.setDescription("The value of this object is used for representing whether SVC is in use or not. For FRSM12 card: Not Supported ")


class _PortSvcShareLcn_Type(Integer32):
    """Custom type portSvcShareLcn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("port-based", 1),
          ("card-based", 2))
    )


_PortSvcShareLcn_Type.__name__ = "Integer32"
_PortSvcShareLcn_Object = MibTableColumn
portSvcShareLcn = _PortSvcShareLcn_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 13),
    _PortSvcShareLcn_Type()
)
portSvcShareLcn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSvcShareLcn.setStatus("current")
if mibBuilder.loadTexts:
    portSvcShareLcn.setDescription("The value of this object identifies the SVC shared LCN type. For FRSM12 card: Not Supported ")


class _PortSvcLcnLow_Type(Integer32):
    """Custom type portSvcLcnLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4015),
    )


_PortSvcLcnLow_Type.__name__ = "Integer32"
_PortSvcLcnLow_Object = MibTableColumn
portSvcLcnLow = _PortSvcLcnLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 14),
    _PortSvcLcnLow_Type()
)
portSvcLcnLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSvcLcnLow.setStatus("current")
if mibBuilder.loadTexts:
    portSvcLcnLow.setDescription("The value of this object identifies the low end of the reserved LCN for SVC. For FRSM12 card: Not Supported ")


class _PortSvcLcnHigh_Type(Integer32):
    """Custom type portSvcLcnHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 4015),
    )


_PortSvcLcnHigh_Type.__name__ = "Integer32"
_PortSvcLcnHigh_Object = MibTableColumn
portSvcLcnHigh = _PortSvcLcnHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 15),
    _PortSvcLcnHigh_Type()
)
portSvcLcnHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSvcLcnHigh.setStatus("current")
if mibBuilder.loadTexts:
    portSvcLcnHigh.setDescription("The value of this object identifies the high end of reserved LCN for SVC. For FRSM12 card: Not Supported ")


class _PortSvcDlciLow_Type(Integer32):
    """Custom type portSvcDlciLow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_PortSvcDlciLow_Type.__name__ = "Integer32"
_PortSvcDlciLow_Object = MibTableColumn
portSvcDlciLow = _PortSvcDlciLow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 16),
    _PortSvcDlciLow_Type()
)
portSvcDlciLow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSvcDlciLow.setStatus("current")
if mibBuilder.loadTexts:
    portSvcDlciLow.setDescription("The value of this object identifies the low end of reserved DLCI for SVC. For FRSM12 card: Not Supported.")


class _PortSvcDlciHigh_Type(Integer32):
    """Custom type portSvcDlciHigh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_PortSvcDlciHigh_Type.__name__ = "Integer32"
_PortSvcDlciHigh_Object = MibTableColumn
portSvcDlciHigh = _PortSvcDlciHigh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 17),
    _PortSvcDlciHigh_Type()
)
portSvcDlciHigh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSvcDlciHigh.setStatus("current")
if mibBuilder.loadTexts:
    portSvcDlciHigh.setDescription("The value of this object identifies the high end of reserved DLCI for SVC. For FRSM12 card: Not Supported.")


class _PortDeleteSvcs_Type(Integer32):
    """Custom type portDeleteSvcs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("delete", 1),
          ("other", 2))
    )


_PortDeleteSvcs_Type.__name__ = "Integer32"
_PortDeleteSvcs_Object = MibTableColumn
portDeleteSvcs = _PortDeleteSvcs_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 18),
    _PortDeleteSvcs_Type()
)
portDeleteSvcs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portDeleteSvcs.setStatus("current")
if mibBuilder.loadTexts:
    portDeleteSvcs.setDescription("The value of this object indicates that all the SVC connections on a given frame relay port has to be deleted. For FRSM12 card: Not Supported ")
_PortIngrSvcBandW_Type = Integer32
_PortIngrSvcBandW_Object = MibTableColumn
portIngrSvcBandW = _PortIngrSvcBandW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 19),
    _PortIngrSvcBandW_Type()
)
portIngrSvcBandW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portIngrSvcBandW.setStatus("current")
if mibBuilder.loadTexts:
    portIngrSvcBandW.setDescription("The value of this object identifies the Ingress bandwidth reserved for SVC. For FRSM12 card: Not Supported ")
_PortEgrSvcBandW_Type = Integer32
_PortEgrSvcBandW_Object = MibTableColumn
portEgrSvcBandW = _PortEgrSvcBandW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 20),
    _PortEgrSvcBandW_Type()
)
portEgrSvcBandW.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portEgrSvcBandW.setStatus("current")
if mibBuilder.loadTexts:
    portEgrSvcBandW.setDescription("The value of this object identifies the Egress bandwidth reserved for SVC. For FRSM12 card: Not Supported.")


class _PortBERTEnable_Type(Integer32):
    """Custom type portBERTEnable based on Integer32"""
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


_PortBERTEnable_Type.__name__ = "Integer32"
_PortBERTEnable_Object = MibTableColumn
portBERTEnable = _PortBERTEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 21),
    _PortBERTEnable_Type()
)
portBERTEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portBERTEnable.setStatus("current")
if mibBuilder.loadTexts:
    portBERTEnable.setDescription("The value of this object enables/disables the Bit Error Rate Testing (BERT) on the frame relay port. For FRSM12 card: Not Supported ")


class _PortEnhancedSIW_Type(Integer32):
    """Custom type portEnhancedSIW based on Integer32"""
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


_PortEnhancedSIW_Type.__name__ = "Integer32"
_PortEnhancedSIW_Object = MibTableColumn
portEnhancedSIW = _PortEnhancedSIW_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 22),
    _PortEnhancedSIW_Type()
)
portEnhancedSIW.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portEnhancedSIW.setStatus("current")
if mibBuilder.loadTexts:
    portEnhancedSIW.setDescription("This variable enables/disables enhanced SIW feature. Enabling this permits support for SIW translation of Appletalk. This feature is supported only in the FRSM-VHS card. This object is not required in FRSM12 since Appletalk is supported by default in FRF.8.1 and FRSM12 supports FRF.8.1 ")


class _PortM32EgrQueueThresh_Type(Integer32):
    """Custom type portM32EgrQueueThresh based on Integer32"""
    defaultValue = 6000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 6000),
    )


_PortM32EgrQueueThresh_Type.__name__ = "Integer32"
_PortM32EgrQueueThresh_Object = MibTableColumn
portM32EgrQueueThresh = _PortM32EgrQueueThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 23),
    _PortM32EgrQueueThresh_Type()
)
portM32EgrQueueThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portM32EgrQueueThresh.setStatus("current")
if mibBuilder.loadTexts:
    portM32EgrQueueThresh.setUnits("bytes")
if mibBuilder.loadTexts:
    portM32EgrQueueThresh.setDescription("This represents the M32 logical port Egress Queue threshold in bytes. Frames will not be queued until the number of bytes in the queue is less than the threshold. The default value is 6000. Using a very low value could under utilize the logical port. This is supported in FRSM 8t1e1 and FRSM 4t1e1 Service Modules only.")


class _PortHeaderLen_Type(Integer32):
    """Custom type portHeaderLen based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("twoOctets", 1),
          ("fourOctets", 2))
    )


_PortHeaderLen_Type.__name__ = "Integer32"
_PortHeaderLen_Object = MibTableColumn
portHeaderLen = _PortHeaderLen_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 24),
    _PortHeaderLen_Type()
)
portHeaderLen.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portHeaderLen.setStatus("current")
if mibBuilder.loadTexts:
    portHeaderLen.setUnits("Octets")
if mibBuilder.loadTexts:
    portHeaderLen.setReference("Q.922 [25]")
if mibBuilder.loadTexts:
    portHeaderLen.setDescription("The value of this object identifies the Q.922 address field length and DLCI length for this UNI/NNI logical port. This object can not be modified if there are any frame relay connections that are configured on the port. This object is not applicable to MGX Release 1.x. ")


class _PortFrameChkSumType_Type(Integer32):
    """Custom type portFrameChkSumType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("crc16", 1),
          ("crc32", 2))
    )


_PortFrameChkSumType_Type.__name__ = "Integer32"
_PortFrameChkSumType_Object = MibTableColumn
portFrameChkSumType = _PortFrameChkSumType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 25),
    _PortFrameChkSumType_Type()
)
portFrameChkSumType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portFrameChkSumType.setStatus("current")
if mibBuilder.loadTexts:
    portFrameChkSumType.setDescription("The value of this object identifies the CRC Length in the HDLC Packet. Applicable for FrameForwarding ports only. This object can not be modified if there are any frame relay connections that are configured on the port. This object is not applicable to MGX Release 1.x. ")


class _PortFileId_Type(Integer32):
    """Custom type portFileId based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PortFileId_Type.__name__ = "Integer32"
_PortFileId_Object = MibTableColumn
portFileId = _PortFileId_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 26),
    _PortFileId_Type()
)
portFileId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portFileId.setStatus("current")
if mibBuilder.loadTexts:
    portFileId.setDescription("The value of this object identifies the Service Class Template(SCT) file ID. The SCT holds the module specific configuration parameters for the frame relay port. This object is not applicable to MGX Release 1.x.")


class _PortOverSubEnable_Type(Integer32):
    """Custom type portOverSubEnable based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_PortOverSubEnable_Type.__name__ = "Integer32"
_PortOverSubEnable_Object = MibTableColumn
portOverSubEnable = _PortOverSubEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 1, 1, 27),
    _PortOverSubEnable_Type()
)
portOverSubEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portOverSubEnable.setStatus("current")
if mibBuilder.loadTexts:
    portOverSubEnable.setDescription(" The value of this object enables/disables the port to be over subscribed. This object is not applicable to MGX Release 1.x. ")


class _PortsUsedLine1_Type(Integer32):
    """Custom type portsUsedLine1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine1_Type.__name__ = "Integer32"
_PortsUsedLine1_Object = MibScalar
portsUsedLine1 = _PortsUsedLine1_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 2),
    _PortsUsedLine1_Type()
)
portsUsedLine1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine1.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine1.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1. This is for line.")


class _PortsUsedLine2_Type(Integer32):
    """Custom type portsUsedLine2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine2_Type.__name__ = "Integer32"
_PortsUsedLine2_Object = MibScalar
portsUsedLine2 = _PortsUsedLine2_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 3),
    _PortsUsedLine2_Type()
)
portsUsedLine2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine2.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine2.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1. This is for line 2.")


class _PortsUsedLine3_Type(Integer32):
    """Custom type portsUsedLine3 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine3_Type.__name__ = "Integer32"
_PortsUsedLine3_Object = MibScalar
portsUsedLine3 = _PortsUsedLine3_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 4),
    _PortsUsedLine3_Type()
)
portsUsedLine3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine3.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine3.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1. The most significant byte is invalid for DS1. This is for line 3.")


class _PortsUsedLine4_Type(Integer32):
    """Custom type portsUsedLine4 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine4_Type.__name__ = "Integer32"
_PortsUsedLine4_Object = MibScalar
portsUsedLine4 = _PortsUsedLine4_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 5),
    _PortsUsedLine4_Type()
)
portsUsedLine4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine4.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine4.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1. The most significant byte is invalid for DS1. This is for line 4.")


class _PortNextAvailable_Type(Integer32):
    """Custom type portNextAvailable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_PortNextAvailable_Type.__name__ = "Integer32"
_PortNextAvailable_Object = MibScalar
portNextAvailable = _PortNextAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 6),
    _PortNextAvailable_Type()
)
portNextAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portNextAvailable.setStatus("current")
if mibBuilder.loadTexts:
    portNextAvailable.setDescription("This variable contains the next UNUSED logical port number. This number can be used in channel config table, the portNextAvailable gets updated if the number gets used to create a logical port. A '0' indicates that no more ports are available. For FRSM12 Card: Not Supported ")


class _PortsUsedLine5_Type(Integer32):
    """Custom type portsUsedLine5 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine5_Type.__name__ = "Integer32"
_PortsUsedLine5_Object = MibScalar
portsUsedLine5 = _PortsUsedLine5_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 7),
    _PortsUsedLine5_Type()
)
portsUsedLine5.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine5.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine5.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1. The most significant byte is invalid for DS1. This is for line 5.")


class _PortsUsedLine6_Type(Integer32):
    """Custom type portsUsedLine6 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine6_Type.__name__ = "Integer32"
_PortsUsedLine6_Object = MibScalar
portsUsedLine6 = _PortsUsedLine6_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 8),
    _PortsUsedLine6_Type()
)
portsUsedLine6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine6.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine6.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1. The most significant byte is invalid for DS1. This is for line 6.")


class _PortsUsedLine7_Type(Integer32):
    """Custom type portsUsedLine7 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine7_Type.__name__ = "Integer32"
_PortsUsedLine7_Object = MibScalar
portsUsedLine7 = _PortsUsedLine7_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 9),
    _PortsUsedLine7_Type()
)
portsUsedLine7.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine7.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine7.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1. The most significant byte is invalid for DS1. This is for line 7.")


class _PortsUsedLine8_Type(Integer32):
    """Custom type portsUsedLine8 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortsUsedLine8_Type.__name__ = "Integer32"
_PortsUsedLine8_Object = MibScalar
portsUsedLine8 = _PortsUsedLine8_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 10),
    _PortsUsedLine8_Type()
)
portsUsedLine8.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portsUsedLine8.setStatus("current")
if mibBuilder.loadTexts:
    portsUsedLine8.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1. The most significant byte is invalid for DS1. This is for line 8.")
_FrPortsUsedLineGrpTable_Object = MibTable
frPortsUsedLineGrpTable = _FrPortsUsedLineGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 11)
)
if mibBuilder.loadTexts:
    frPortsUsedLineGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortsUsedLineGrpTable.setDescription("This table Contains information on the DS0 time slots used in each DS1 interface.")
_FrPortsUsedLineGrpEntry_Object = MibTableRow
frPortsUsedLineGrpEntry = _FrPortsUsedLineGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 11, 1)
)
frPortsUsedLineGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-PORT-MIB", "frPortsUsedLineIndex"),
)
if mibBuilder.loadTexts:
    frPortsUsedLineGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortsUsedLineGrpEntry.setDescription("An entry for each DS1 interface.")


class _FrPortsUsedLineIndex_Type(Integer32):
    """Custom type frPortsUsedLineIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 56),
    )


_FrPortsUsedLineIndex_Type.__name__ = "Integer32"
_FrPortsUsedLineIndex_Object = MibTableColumn
frPortsUsedLineIndex = _FrPortsUsedLineIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 11, 1, 1),
    _FrPortsUsedLineIndex_Type()
)
frPortsUsedLineIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    frPortsUsedLineIndex.setStatus("current")
if mibBuilder.loadTexts:
    frPortsUsedLineIndex.setDescription("This object uniquely identifies the DS1 interface.")


class _FrPortsUsedLine_Type(Integer32):
    """Custom type frPortsUsedLine based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_FrPortsUsedLine_Type.__name__ = "Integer32"
_FrPortsUsedLine_Object = MibTableColumn
frPortsUsedLine = _FrPortsUsedLine_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 1, 11, 1, 2),
    _FrPortsUsedLine_Type()
)
frPortsUsedLine.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    frPortsUsedLine.setStatus("current")
if mibBuilder.loadTexts:
    frPortsUsedLine.setDescription("The value of this object provides the information on DS0 time slots used by the DS1 identified by 'frPortsUsedLineIndex' object. A bit set represents a DS0 that is used by all the logical ports defined so far for DS1 interface. The most significant byte is invalid for DS1.")
_FrPortServiceQueGrpTable_Object = MibTable
frPortServiceQueGrpTable = _FrPortServiceQueGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    frPortServiceQueGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortServiceQueGrpTable.setDescription("The config table is for logical port interface. In FRSM-VHS, there are 256 entries for FRSM-2CT3 card and 2 entries for FRSM-T3/E3/HS2/T3B/E3B/HS2B-HSSI cards and 8 entries for FRSM-HS2B-12IN1. The table is supported only in FRSM-VHS when the object egrQosFeature in the cardSpecific group is set to egrQosFeatureEnabled. ")
_FrPortServiceQueGrpEntry_Object = MibTableRow
frPortServiceQueGrpEntry = _FrPortServiceQueGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1)
)
frPortServiceQueGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-PORT-MIB", "frServPortNum"),
    (0, "CISCO-WAN-FR-PORT-MIB", "portServiceQueueNo"),
)
if mibBuilder.loadTexts:
    frPortServiceQueGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortServiceQueGrpEntry.setDescription(" An entry for logical port.")


class _FrServPortNum_Type(Integer32):
    """Custom type frServPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_FrServPortNum_Type.__name__ = "Integer32"
_FrServPortNum_Object = MibTableColumn
frServPortNum = _FrServPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 1),
    _FrServPortNum_Type()
)
frServPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    frServPortNum.setStatus("current")
if mibBuilder.loadTexts:
    frServPortNum.setDescription("This is the frame relay port number. The value of this object must match with the value of object 'portNum' in frPortCnfPortGrpTable.")


class _PortServiceQueueNo_Type(Integer32):
    """Custom type portServiceQueueNo based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("highpriorityQ", 1),
          ("rtVBRQ", 2),
          ("nrtVBRandABRQ", 3),
          ("uBRQ", 4),
          ("queue5", 5),
          ("queue6", 6),
          ("queue7", 7),
          ("queue8", 8))
    )


_PortServiceQueueNo_Type.__name__ = "Integer32"
_PortServiceQueueNo_Object = MibTableColumn
portServiceQueueNo = _PortServiceQueueNo_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 2),
    _PortServiceQueueNo_Type()
)
portServiceQueueNo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portServiceQueueNo.setStatus("current")
if mibBuilder.loadTexts:
    portServiceQueueNo.setDescription("This identifies the Q depending on the Service Type 1 High Priority Queue 2 rt VBR Queue 3 nrt VBR and ABR Queue 4 UBR Queue queue5(5) to queue8(8) are reserved for future use There are 8 queues but only four are being used as of now. ")


class _PortEgresQDepth_Type(Integer32):
    """Custom type portEgresQDepth based on Integer32"""
    defaultValue = 1048575

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2097151),
    )


_PortEgresQDepth_Type.__name__ = "Integer32"
_PortEgresQDepth_Object = MibTableColumn
portEgresQDepth = _PortEgresQDepth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 3),
    _PortEgresQDepth_Type()
)
portEgresQDepth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portEgresQDepth.setStatus("current")
if mibBuilder.loadTexts:
    portEgresQDepth.setDescription("Indicates the peak Egress queue depth for the frame relay port. The total queue depth of all connections mapped to this queue should not exceed this value.")


class _PortEgresECNThresh_Type(Integer32):
    """Custom type portEgresECNThresh based on Integer32"""
    defaultValue = 104857

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2097151),
    )


_PortEgresECNThresh_Type.__name__ = "Integer32"
_PortEgresECNThresh_Object = MibTableColumn
portEgresECNThresh = _PortEgresECNThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 4),
    _PortEgresECNThresh_Type()
)
portEgresECNThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portEgresECNThresh.setStatus("current")
if mibBuilder.loadTexts:
    portEgresECNThresh.setDescription("ECN threshold for the frame relay port. If the total queue depth of all connections mapped to this port queue exceeds this threshold, then the appropriate ECN bit (FECN in the downstream direction and BECN in the upstream direction) get set.")


class _PortEgresDEThresh_Type(Integer32):
    """Custom type portEgresDEThresh based on Integer32"""
    defaultValue = 524287

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2097151),
    )


_PortEgresDEThresh_Type.__name__ = "Integer32"
_PortEgresDEThresh_Object = MibTableColumn
portEgresDEThresh = _PortEgresDEThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 5),
    _PortEgresDEThresh_Type()
)
portEgresDEThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portEgresDEThresh.setStatus("current")
if mibBuilder.loadTexts:
    portEgresDEThresh.setDescription("DE threshold for the frame relay port. If the total queue depth of all connections mapped to this port queue exceeds this threshold, and the DE bit is set in the incoming frame, then the frame gets dropped.")


class _PortQBwInc_Type(Integer32):
    """Custom type portQBwInc based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16383),
    )


_PortQBwInc_Type.__name__ = "Integer32"
_PortQBwInc_Object = MibTableColumn
portQBwInc = _PortQBwInc_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 6),
    _PortQBwInc_Type()
)
portQBwInc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portQBwInc.setStatus("current")
if mibBuilder.loadTexts:
    portQBwInc.setDescription("Denotes the bandwidth increment for this port queue. The bandwidth increment is the percentage of the port bandwidth used by all connections mapped to a particular queue scaled by the value 16384.")
_PortBytesDiscXceedQueFull_Type = Counter32
_PortBytesDiscXceedQueFull_Object = MibTableColumn
portBytesDiscXceedQueFull = _PortBytesDiscXceedQueFull_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 7),
    _PortBytesDiscXceedQueFull_Type()
)
portBytesDiscXceedQueFull.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portBytesDiscXceedQueFull.setStatus("current")
if mibBuilder.loadTexts:
    portBytesDiscXceedQueFull.setUnits("Bytes")
if mibBuilder.loadTexts:
    portBytesDiscXceedQueFull.setDescription("Counter maintained for the no of bytes discarded due to port queue depth exceeded.")
_PortBytesDiscXceedDEThresh_Type = Counter32
_PortBytesDiscXceedDEThresh_Object = MibTableColumn
portBytesDiscXceedDEThresh = _PortBytesDiscXceedDEThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 1, 4, 1, 1, 8),
    _PortBytesDiscXceedDEThresh_Type()
)
portBytesDiscXceedDEThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portBytesDiscXceedDEThresh.setStatus("current")
if mibBuilder.loadTexts:
    portBytesDiscXceedDEThresh.setUnits("Bytes")
if mibBuilder.loadTexts:
    portBytesDiscXceedDEThresh.setDescription("Counter maintained for the no of bytes discarded due to DE threshold exceeded.")
_FrPortCntPortGrp_ObjectIdentity = ObjectIdentity
frPortCntPortGrp = _FrPortCntPortGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1)
)
_FrPortCntPortGrpTable_Object = MibTable
frPortCntPortGrpTable = _FrPortCntPortGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    frPortCntPortGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortCntPortGrpTable.setDescription("The config table is for logical port interface there are upto 248 entries (for 8 E1s) or 192 (for 8 T1s). In FRSM-VHS, there is support for upto 256 entries. ")
_FrPortCntPortGrpEntry_Object = MibTableRow
frPortCntPortGrpEntry = _FrPortCntPortGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1)
)
frPortCntPortGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-PORT-MIB", "cntPortNum"),
)
if mibBuilder.loadTexts:
    frPortCntPortGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortCntPortGrpEntry.setDescription(" An entry for logical port ")


class _CntPortNum_Type(Integer32):
    """Custom type cntPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CntPortNum_Type.__name__ = "Integer32"
_CntPortNum_Object = MibTableColumn
cntPortNum = _CntPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 1),
    _CntPortNum_Type()
)
cntPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cntPortNum.setDescription("This is the frame relay(logical) port number. The value of this object must be same as the value of object 'portNum' in frPortCnfPortGrpTable.")
_RcvPortFrames_Type = Counter32
_RcvPortFrames_Object = MibTableColumn
rcvPortFrames = _RcvPortFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 2),
    _RcvPortFrames_Type()
)
rcvPortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFrames.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFrames.setDescription("The number of frames Received on the ingress.")
_RcvPortBytes_Type = Counter32
_RcvPortBytes_Object = MibTableColumn
rcvPortBytes = _RcvPortBytes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 3),
    _RcvPortBytes_Type()
)
rcvPortBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortBytes.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    rcvPortBytes.setDescription("The number of bytes Received on the ingress.")
_RcvPortFramesDE_Type = Counter32
_RcvPortFramesDE_Object = MibTableColumn
rcvPortFramesDE = _RcvPortFramesDE_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 4),
    _RcvPortFramesDE_Type()
)
rcvPortFramesDE.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesDE.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesDE.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesDE.setDescription("The number of frames with DE bit set received on the ingress.")
_RcvPortFramesFECN_Type = Counter32
_RcvPortFramesFECN_Object = MibTableColumn
rcvPortFramesFECN = _RcvPortFramesFECN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 5),
    _RcvPortFramesFECN_Type()
)
rcvPortFramesFECN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesFECN.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesFECN.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesFECN.setDescription("The number of frames with FECN bit set received on the ingress.")
_RcvPortFramesBECN_Type = Counter32
_RcvPortFramesBECN_Object = MibTableColumn
rcvPortFramesBECN = _RcvPortFramesBECN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 6),
    _RcvPortFramesBECN_Type()
)
rcvPortFramesBECN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesBECN.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesBECN.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesBECN.setDescription("The number of frames with BECN bit set received on the ingress.")
_RcvFramesDiscCRCError_Type = Counter32
_RcvFramesDiscCRCError_Object = MibTableColumn
rcvFramesDiscCRCError = _RcvFramesDiscCRCError_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 7),
    _RcvFramesDiscCRCError_Type()
)
rcvFramesDiscCRCError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesDiscCRCError.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesDiscCRCError.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesDiscCRCError.setDescription("The number of frames discarded on the ingress due to CRC error.")
_RcvFramesDiscAlignmentError_Type = Counter32
_RcvFramesDiscAlignmentError_Object = MibTableColumn
rcvFramesDiscAlignmentError = _RcvFramesDiscAlignmentError_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 8),
    _RcvFramesDiscAlignmentError_Type()
)
rcvFramesDiscAlignmentError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesDiscAlignmentError.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesDiscAlignmentError.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesDiscAlignmentError.setDescription("The number of frames discarded on the ingress due to Alignment error.")
_RcvFramesDiscIllegalLen_Type = Counter32
_RcvFramesDiscIllegalLen_Object = MibTableColumn
rcvFramesDiscIllegalLen = _RcvFramesDiscIllegalLen_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 9),
    _RcvFramesDiscIllegalLen_Type()
)
rcvFramesDiscIllegalLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesDiscIllegalLen.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesDiscIllegalLen.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesDiscIllegalLen.setDescription("The number of frames discarded on the ingress due to illegal length.")
_RcvFramesDiscIllegalHeader_Type = Counter32
_RcvFramesDiscIllegalHeader_Object = MibTableColumn
rcvFramesDiscIllegalHeader = _RcvFramesDiscIllegalHeader_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 10),
    _RcvFramesDiscIllegalHeader_Type()
)
rcvFramesDiscIllegalHeader.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesDiscIllegalHeader.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesDiscIllegalHeader.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesDiscIllegalHeader.setDescription("The number of frames discarded on the ingress due to illegal header.")
_RcvFramesAbort_Type = Counter32
_RcvFramesAbort_Object = MibTableColumn
rcvFramesAbort = _RcvFramesAbort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 11),
    _RcvFramesAbort_Type()
)
rcvFramesAbort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesAbort.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesAbort.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesAbort.setDescription("The number of received frames aborted ")
_RcvFramesUnknownDLCI_Type = Counter32
_RcvFramesUnknownDLCI_Object = MibTableColumn
rcvFramesUnknownDLCI = _RcvFramesUnknownDLCI_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 12),
    _RcvFramesUnknownDLCI_Type()
)
rcvFramesUnknownDLCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesUnknownDLCI.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesUnknownDLCI.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesUnknownDLCI.setDescription("The number of frames received with an unknown DLCI.")
_RcvLastUnknownDLCI_Type = Integer32
_RcvLastUnknownDLCI_Object = MibTableColumn
rcvLastUnknownDLCI = _RcvLastUnknownDLCI_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 13),
    _RcvLastUnknownDLCI_Type()
)
rcvLastUnknownDLCI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvLastUnknownDLCI.setStatus("current")
if mibBuilder.loadTexts:
    rcvLastUnknownDLCI.setDescription("The last unknown DLCI received.")
_RcvPortFramesTaggedFECN_Type = Counter32
_RcvPortFramesTaggedFECN_Object = MibTableColumn
rcvPortFramesTaggedFECN = _RcvPortFramesTaggedFECN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 14),
    _RcvPortFramesTaggedFECN_Type()
)
rcvPortFramesTaggedFECN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedFECN.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedFECN.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedFECN.setDescription("The number of frames received that were tagged with FECN bit.")
_RcvPortFramesTaggedBECN_Type = Counter32
_RcvPortFramesTaggedBECN_Object = MibTableColumn
rcvPortFramesTaggedBECN = _RcvPortFramesTaggedBECN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 15),
    _RcvPortFramesTaggedBECN_Type()
)
rcvPortFramesTaggedBECN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedBECN.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedBECN.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedBECN.setDescription("The number of frames received that were tagged with BECN bit.")
_RcvPortFramesTaggedDE_Type = Counter32
_RcvPortFramesTaggedDE_Object = MibTableColumn
rcvPortFramesTaggedDE = _RcvPortFramesTaggedDE_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 16),
    _RcvPortFramesTaggedDE_Type()
)
rcvPortFramesTaggedDE.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedDE.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedDE.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesTaggedDE.setDescription("The number of frames received that were tagged with DE bit.")
_RcvPortFramesDiscXceedDEThresh_Type = Counter32
_RcvPortFramesDiscXceedDEThresh_Object = MibTableColumn
rcvPortFramesDiscXceedDEThresh = _RcvPortFramesDiscXceedDEThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 17),
    _RcvPortFramesDiscXceedDEThresh_Type()
)
rcvPortFramesDiscXceedDEThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesDiscXceedDEThresh.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesDiscXceedDEThresh.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvPortFramesDiscXceedDEThresh.setDescription("The number of frames discarded on the ingress due to exceeded DE Threshold.")
_RcvPortKbpsAIR_Type = Integer32
_RcvPortKbpsAIR_Object = MibTableColumn
rcvPortKbpsAIR = _RcvPortKbpsAIR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 18),
    _RcvPortKbpsAIR_Type()
)
rcvPortKbpsAIR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortKbpsAIR.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortKbpsAIR.setUnits("kbps")
if mibBuilder.loadTexts:
    rcvPortKbpsAIR.setDescription("Received Average Information Rate in KBPS.")
_RcvBufNotAvailable_Type = Counter32
_RcvBufNotAvailable_Object = MibTableColumn
rcvBufNotAvailable = _RcvBufNotAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 19),
    _RcvBufNotAvailable_Type()
)
rcvBufNotAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvBufNotAvailable.setStatus("current")
if mibBuilder.loadTexts:
    rcvBufNotAvailable.setDescription("The number of times the receiver is turned off ")
_XmtPortFrames_Type = Counter32
_XmtPortFrames_Object = MibTableColumn
xmtPortFrames = _XmtPortFrames_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 20),
    _XmtPortFrames_Type()
)
xmtPortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFrames.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtPortFrames.setDescription("The number of frames transmitted.")
_XmtPortBytes_Type = Counter32
_XmtPortBytes_Object = MibTableColumn
xmtPortBytes = _XmtPortBytes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 21),
    _XmtPortBytes_Type()
)
xmtPortBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortBytes.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    xmtPortBytes.setDescription("The number of bytes transmitted.")
_XmtPortFramesFECN_Type = Counter32
_XmtPortFramesFECN_Object = MibTableColumn
xmtPortFramesFECN = _XmtPortFramesFECN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 22),
    _XmtPortFramesFECN_Type()
)
xmtPortFramesFECN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFramesFECN.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFramesFECN.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtPortFramesFECN.setDescription("The number of frames transmitted with FECN bit already set.")
_XmtPortFramesBECN_Type = Counter32
_XmtPortFramesBECN_Object = MibTableColumn
xmtPortFramesBECN = _XmtPortFramesBECN_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 23),
    _XmtPortFramesBECN_Type()
)
xmtPortFramesBECN.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFramesBECN.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFramesBECN.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtPortFramesBECN.setDescription("The number of frames transmitted with BECN bit already set.")
_XmtPortFramesDiscXceedQDepth_Type = Counter32
_XmtPortFramesDiscXceedQDepth_Object = MibTableColumn
xmtPortFramesDiscXceedQDepth = _XmtPortFramesDiscXceedQDepth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 24),
    _XmtPortFramesDiscXceedQDepth_Type()
)
xmtPortFramesDiscXceedQDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFramesDiscXceedQDepth.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFramesDiscXceedQDepth.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtPortFramesDiscXceedQDepth.setDescription("The number of frames discarded on the egress due to exceeded queue depth For FRSM12 Card: Not Supported ")
_XmtPortBytesDiscXceedQDepth_Type = Counter32
_XmtPortBytesDiscXceedQDepth_Object = MibTableColumn
xmtPortBytesDiscXceedQDepth = _XmtPortBytesDiscXceedQDepth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 25),
    _XmtPortBytesDiscXceedQDepth_Type()
)
xmtPortBytesDiscXceedQDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortBytesDiscXceedQDepth.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortBytesDiscXceedQDepth.setUnits("Bytes")
if mibBuilder.loadTexts:
    xmtPortBytesDiscXceedQDepth.setDescription("The number of bytes discarded on the egress due to exceeded queue depth For FRSM12 Card: Not Supported ")
_XmtPortFramesDuringLMIAlarm_Type = Counter32
_XmtPortFramesDuringLMIAlarm_Object = MibTableColumn
xmtPortFramesDuringLMIAlarm = _XmtPortFramesDuringLMIAlarm_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 26),
    _XmtPortFramesDuringLMIAlarm_Type()
)
xmtPortFramesDuringLMIAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFramesDuringLMIAlarm.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFramesDuringLMIAlarm.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtPortFramesDuringLMIAlarm.setDescription("The number of frames transmitted during LMI logical port alarm ")
_XmtPortBytesDuringLMIAlarm_Type = Counter32
_XmtPortBytesDuringLMIAlarm_Object = MibTableColumn
xmtPortBytesDuringLMIAlarm = _XmtPortBytesDuringLMIAlarm_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 27),
    _XmtPortBytesDuringLMIAlarm_Type()
)
xmtPortBytesDuringLMIAlarm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortBytesDuringLMIAlarm.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortBytesDuringLMIAlarm.setUnits("Bytes")
if mibBuilder.loadTexts:
    xmtPortBytesDuringLMIAlarm.setDescription("The number of bytes transmitted during LMI logical port alarm ")
_XmtFramesAbort_Type = Counter32
_XmtFramesAbort_Object = MibTableColumn
xmtFramesAbort = _XmtFramesAbort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 28),
    _XmtFramesAbort_Type()
)
xmtFramesAbort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtFramesAbort.setStatus("current")
if mibBuilder.loadTexts:
    xmtFramesAbort.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtFramesAbort.setDescription("The number of transmit frames aborted For FRSM12 Card: Not Supported ")
_XmtFramesUnderrun_Type = Counter32
_XmtFramesUnderrun_Object = MibTableColumn
xmtFramesUnderrun = _XmtFramesUnderrun_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 29),
    _XmtFramesUnderrun_Type()
)
xmtFramesUnderrun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtFramesUnderrun.setStatus("current")
if mibBuilder.loadTexts:
    xmtFramesUnderrun.setUnits("Frames")
if mibBuilder.loadTexts:
    xmtFramesUnderrun.setDescription("The number of frames discarded due to underrun.")
_XmtPortKbpsAIR_Type = Integer32
_XmtPortKbpsAIR_Object = MibTableColumn
xmtPortKbpsAIR = _XmtPortKbpsAIR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 30),
    _XmtPortKbpsAIR_Type()
)
xmtPortKbpsAIR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortKbpsAIR.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortKbpsAIR.setUnits("Kbps")
if mibBuilder.loadTexts:
    xmtPortKbpsAIR.setDescription("Transmit Average Information Rate in KBPS.")
_XmtBufNotAvailable_Type = Counter32
_XmtBufNotAvailable_Object = MibTableColumn
xmtBufNotAvailable = _XmtBufNotAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 31),
    _XmtBufNotAvailable_Type()
)
xmtBufNotAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtBufNotAvailable.setStatus("current")
if mibBuilder.loadTexts:
    xmtBufNotAvailable.setDescription("The number of times the transmitter is turned off For FRSM12 Card: Not Supported ")


class _PortClrButton_Type(Integer32):
    """Custom type portClrButton based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noaction", 1),
          ("clear", 2))
    )


_PortClrButton_Type.__name__ = "Integer32"
_PortClrButton_Object = MibTableColumn
portClrButton = _PortClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 32),
    _PortClrButton_Type()
)
portClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    portClrButton.setStatus("current")
if mibBuilder.loadTexts:
    portClrButton.setDescription("The value of this object is used for clearing all the port related statistics counters. clear(2) : Clears the Counters. noaction(1) : No action taken.")
_RcvFramesDiscNoChan_Type = Counter32
_RcvFramesDiscNoChan_Object = MibTableColumn
rcvFramesDiscNoChan = _RcvFramesDiscNoChan_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 33),
    _RcvFramesDiscNoChan_Type()
)
rcvFramesDiscNoChan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesDiscNoChan.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesDiscNoChan.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesDiscNoChan.setDescription("The number of frames received when no channel is setup.")
_RcvFramesDiscOverrun_Type = Counter32
_RcvFramesDiscOverrun_Object = MibTableColumn
rcvFramesDiscOverrun = _RcvFramesDiscOverrun_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 34),
    _RcvFramesDiscOverrun_Type()
)
rcvFramesDiscOverrun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvFramesDiscOverrun.setStatus("current")
if mibBuilder.loadTexts:
    rcvFramesDiscOverrun.setUnits("Frames")
if mibBuilder.loadTexts:
    rcvFramesDiscOverrun.setDescription(" The number of frames discarded in Ingress direction due to FIFO overrun in HDLC Controller. This object is not applicable to MGX Release 1.x ")
_RcvPortFramesDiscard_Type = Counter32
_RcvPortFramesDiscard_Object = MibTableColumn
rcvPortFramesDiscard = _RcvPortFramesDiscard_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 35),
    _RcvPortFramesDiscard_Type()
)
rcvPortFramesDiscard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortFramesDiscard.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortFramesDiscard.setDescription(" Number of framesdiscarded in the ingress direction by the port ")
_XmtPortFramesDE_Type = Counter32
_XmtPortFramesDE_Object = MibTableColumn
xmtPortFramesDE = _XmtPortFramesDE_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 36),
    _XmtPortFramesDE_Type()
)
xmtPortFramesDE.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFramesDE.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFramesDE.setDescription(" Number of frames transmitted in the egress direction by the port with DE bit set to 1 ")
_XmtPortBytesDE_Type = Counter32
_XmtPortBytesDE_Object = MibTableColumn
xmtPortBytesDE = _XmtPortBytesDE_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 37),
    _XmtPortBytesDE_Type()
)
xmtPortBytesDE.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortBytesDE.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortBytesDE.setDescription(" Number of bytes transmitted in the egress direction by the port with DE bit set to 1 ")
_RcvPortBytesDE_Type = Counter32
_RcvPortBytesDE_Object = MibTableColumn
rcvPortBytesDE = _RcvPortBytesDE_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 38),
    _RcvPortBytesDE_Type()
)
rcvPortBytesDE.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortBytesDE.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortBytesDE.setDescription(" Number of bytes received in the ingress direction by the port with DE bit set to 1 ")
_XmtPortFramesDiscXceedDEThresh_Type = Counter32
_XmtPortFramesDiscXceedDEThresh_Object = MibTableColumn
xmtPortFramesDiscXceedDEThresh = _XmtPortFramesDiscXceedDEThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 39),
    _XmtPortFramesDiscXceedDEThresh_Type()
)
xmtPortFramesDiscXceedDEThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortFramesDiscXceedDEThresh.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortFramesDiscXceedDEThresh.setDescription(" Number of frames discarded in the egress direction by the port due to exceeded DE Threshold ")
_XmtPortBytesDiscXceedDEThresh_Type = Counter32
_XmtPortBytesDiscXceedDEThresh_Object = MibTableColumn
xmtPortBytesDiscXceedDEThresh = _XmtPortBytesDiscXceedDEThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 40),
    _XmtPortBytesDiscXceedDEThresh_Type()
)
xmtPortBytesDiscXceedDEThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    xmtPortBytesDiscXceedDEThresh.setStatus("current")
if mibBuilder.loadTexts:
    xmtPortBytesDiscXceedDEThresh.setDescription(" Number of bytes discarded in the egress direction by the port due to exceeded DE Threshold ")
_RcvPortBytesDiscXceedDEThresh_Type = Counter32
_RcvPortBytesDiscXceedDEThresh_Object = MibTableColumn
rcvPortBytesDiscXceedDEThresh = _RcvPortBytesDiscXceedDEThresh_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 2, 1, 1, 1, 41),
    _RcvPortBytesDiscXceedDEThresh_Type()
)
rcvPortBytesDiscXceedDEThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rcvPortBytesDiscXceedDEThresh.setStatus("current")
if mibBuilder.loadTexts:
    rcvPortBytesDiscXceedDEThresh.setDescription(" Number of bytes discarded in the ingress direction by the port due to exceeded DE Threshold ")
_FrPortStateGrp_ObjectIdentity = ObjectIdentity
frPortStateGrp = _FrPortStateGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3)
)
_FrPortStateGrpTable_Object = MibTable
frPortStateGrpTable = _FrPortStateGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    frPortStateGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    frPortStateGrpTable.setDescription("Table of transmit/receive states of ports. ")
_FrPortStateGrpEntry_Object = MibTableRow
frPortStateGrpEntry = _FrPortStateGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1)
)
frPortStateGrpEntry.setIndexNames(
    (0, "CISCO-WAN-FR-PORT-MIB", "statePortNum"),
)
if mibBuilder.loadTexts:
    frPortStateGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    frPortStateGrpEntry.setDescription("An entry for logical port. ")


class _StatePortNum_Type(Integer32):
    """Custom type statePortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_StatePortNum_Type.__name__ = "Integer32"
_StatePortNum_Object = MibTableColumn
statePortNum = _StatePortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1, 1),
    _StatePortNum_Type()
)
statePortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    statePortNum.setStatus("current")
if mibBuilder.loadTexts:
    statePortNum.setDescription("This is the frame relay(logical) port number. The value of this object must match with the value of object 'portNum' in frPortCnfPortGrpTable.")


class _PortState_Type(Integer32):
    """Custom type portState based on Integer32"""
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
              15)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("active", 2),
          ("remoteLoopback", 3),
          ("failedDueToLine", 4),
          ("failedDueToSignalling", 5),
          ("inactive", 6),
          ("inBert", 7),
          ("farEndRemoteLoopback", 8),
          ("latchDS0DropFeLoop", 9),
          ("latchDS0LineFeLoop", 10),
          ("latchOcuFeLoop", 11),
          ("latchCsuFeLoop", 12),
          ("latchDsuFeLoop", 13),
          ("latchHL96FeLoop", 14),
          ("v54PolynomialFeLoop", 15))
    )


_PortState_Type.__name__ = "Integer32"
_PortState_Object = MibTableColumn
portState = _PortState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1, 2),
    _PortState_Type()
)
portState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portState.setStatus("current")
if mibBuilder.loadTexts:
    portState.setDescription("This variable indicates the state of the logical port ")


class _PortSignallingState_Type(Integer32):
    """Custom type portSignallingState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_PortSignallingState_Type.__name__ = "Integer32"
_PortSignallingState_Object = MibTableColumn
portSignallingState = _PortSignallingState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1, 3),
    _PortSignallingState_Type()
)
portSignallingState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portSignallingState.setStatus("current")
if mibBuilder.loadTexts:
    portSignallingState.setDescription("Bit 0 = 0 -> LMI O.K. or not enabled Bit 0 = 1 -> LMI failed Bit 1 = 0 -> CLLM O.K. or not enabled Bit 1 = 1 -> CLLM failed ")


class _PortOversubscribed_Type(Integer32):
    """Custom type portOversubscribed based on Integer32"""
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


_PortOversubscribed_Type.__name__ = "Integer32"
_PortOversubscribed_Object = MibTableColumn
portOversubscribed = _PortOversubscribed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1, 4),
    _PortOversubscribed_Type()
)
portOversubscribed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portOversubscribed.setStatus("current")
if mibBuilder.loadTexts:
    portOversubscribed.setDescription("This variable indicates the whether the port is over subscribed or not.")


class _PortIngrPercentUtil_Type(Integer32):
    """Custom type portIngrPercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_PortIngrPercentUtil_Type.__name__ = "Integer32"
_PortIngrPercentUtil_Object = MibTableColumn
portIngrPercentUtil = _PortIngrPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1, 5),
    _PortIngrPercentUtil_Type()
)
portIngrPercentUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portIngrPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    portIngrPercentUtil.setDescription("Percentage Utilization of the Port in the Ingress direction.")


class _PortEgrPercentUtil_Type(Integer32):
    """Custom type portEgrPercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_PortEgrPercentUtil_Type.__name__ = "Integer32"
_PortEgrPercentUtil_Object = MibTableColumn
portEgrPercentUtil = _PortEgrPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 1, 1, 3, 1, 1, 6),
    _PortEgrPercentUtil_Type()
)
portEgrPercentUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    portEgrPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    portEgrPercentUtil.setDescription("Percentage Utilization of the Port in the Egress direction.")
_CiscoWanFrPortMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanFrPortMIBConformance = _CiscoWanFrPortMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2)
)
_CiscoWanFrPortMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanFrPortMIBGroups = _CiscoWanFrPortMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1)
)
_CiscoWanFrPortMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanFrPortMIBCompliances = _CiscoWanFrPortMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 2)
)

# Managed Objects groups

ciscoWanFrPortConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 1)
)
ciscoWanFrPortConfGroup.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "portNum"),
        ("CISCO-WAN-FR-PORT-MIB", "portLineNum"),
        ("CISCO-WAN-FR-PORT-MIB", "portRowStatus"),
        ("CISCO-WAN-FR-PORT-MIB", "portDs0ConfigBitMap"),
        ("CISCO-WAN-FR-PORT-MIB", "portDs0Speed"),
        ("CISCO-WAN-FR-PORT-MIB", "portFlagsBetweenFrames"),
        ("CISCO-WAN-FR-PORT-MIB", "portEqueueServiceRatio"),
        ("CISCO-WAN-FR-PORT-MIB", "portSpeed"),
        ("CISCO-WAN-FR-PORT-MIB", "portAdmin"),
        ("CISCO-WAN-FR-PORT-MIB", "portType"),
        ("CISCO-WAN-FR-PORT-MIB", "portBERTEnable"),
        ("CISCO-WAN-FR-PORT-MIB", "portEnhancedSIW"),
        ("CISCO-WAN-FR-PORT-MIB", "portM32EgrQueueThresh"),
        ("CISCO-WAN-FR-PORT-MIB", "portHeaderLen"),
        ("CISCO-WAN-FR-PORT-MIB", "portFrameChkSumType"),
        ("CISCO-WAN-FR-PORT-MIB", "portFileId"),
        ("CISCO-WAN-FR-PORT-MIB", "portOverSubEnable"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortConfGroup.setDescription("The collection of objects which are used to represent Frame Relay Port information.")

ciscoWanFrPortSvcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 2)
)
ciscoWanFrPortSvcGroup.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "portSvcStatus"),
        ("CISCO-WAN-FR-PORT-MIB", "portSvcInUse"),
        ("CISCO-WAN-FR-PORT-MIB", "portSvcShareLcn"),
        ("CISCO-WAN-FR-PORT-MIB", "portSvcLcnLow"),
        ("CISCO-WAN-FR-PORT-MIB", "portSvcLcnHigh"),
        ("CISCO-WAN-FR-PORT-MIB", "portSvcDlciLow"),
        ("CISCO-WAN-FR-PORT-MIB", "portSvcDlciHigh"),
        ("CISCO-WAN-FR-PORT-MIB", "portDeleteSvcs"),
        ("CISCO-WAN-FR-PORT-MIB", "portIngrSvcBandW"),
        ("CISCO-WAN-FR-PORT-MIB", "portEgrSvcBandW"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortSvcGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortSvcGroup.setDescription("The collection of objects which are used to represent SVC characteristics of a Frame Relay Port.")

ciscoWanFrPortDs0InDs1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 3)
)
ciscoWanFrPortDs0InDs1Group.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "portsUsedLine1"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine2"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine3"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine4"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine5"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine6"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine7"),
        ("CISCO-WAN-FR-PORT-MIB", "portsUsedLine8"),
        ("CISCO-WAN-FR-PORT-MIB", "portNextAvailable"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortDs0InDs1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortDs0InDs1Group.setDescription("The objects representing the DS0(in DS1) that are used by the frame relay logical ports.")

ciscoWanFrPortStateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 4)
)
ciscoWanFrPortStateGroup.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "statePortNum"),
        ("CISCO-WAN-FR-PORT-MIB", "portState"),
        ("CISCO-WAN-FR-PORT-MIB", "portSignallingState"),
        ("CISCO-WAN-FR-PORT-MIB", "portOversubscribed"),
        ("CISCO-WAN-FR-PORT-MIB", "portIngrPercentUtil"),
        ("CISCO-WAN-FR-PORT-MIB", "portEgrPercentUtil"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortStateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortStateGroup.setDescription("The collection of objects related to state information of Frame Relay Ports.")

ciscoWanFrPortStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 5)
)
ciscoWanFrPortStatsGroup.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "cntPortNum"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFrames"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortBytes"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesDE"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesFECN"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesBECN"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesDiscCRCError"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesDiscAlignmentError"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesDiscIllegalLen"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesDiscIllegalHeader"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesAbort"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesUnknownDLCI"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvLastUnknownDLCI"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesTaggedFECN"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesTaggedBECN"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesTaggedDE"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesDiscXceedDEThresh"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortKbpsAIR"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvBufNotAvailable"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFrames"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortBytes"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFramesFECN"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFramesBECN"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFramesDiscXceedQDepth"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortBytesDiscXceedQDepth"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFramesDuringLMIAlarm"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortBytesDuringLMIAlarm"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtFramesAbort"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtFramesUnderrun"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortKbpsAIR"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtBufNotAvailable"),
        ("CISCO-WAN-FR-PORT-MIB", "portClrButton"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesDiscNoChan"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvFramesDiscOverrun"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortFramesDiscard"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFramesDE"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortBytesDE"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortBytesDE"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortFramesDiscXceedDEThresh"),
        ("CISCO-WAN-FR-PORT-MIB", "xmtPortBytesDiscXceedDEThresh"),
        ("CISCO-WAN-FR-PORT-MIB", "rcvPortBytesDiscXceedDEThresh"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortStatsGroup.setDescription("The collection of objects related to statistics information of frame relay ports.")

ciscoWanFrPortServiceQueueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 6)
)
ciscoWanFrPortServiceQueueGroup.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "frServPortNum"),
        ("CISCO-WAN-FR-PORT-MIB", "portServiceQueueNo"),
        ("CISCO-WAN-FR-PORT-MIB", "portEgresQDepth"),
        ("CISCO-WAN-FR-PORT-MIB", "portEgresECNThresh"),
        ("CISCO-WAN-FR-PORT-MIB", "portEgresDEThresh"),
        ("CISCO-WAN-FR-PORT-MIB", "portQBwInc"),
        ("CISCO-WAN-FR-PORT-MIB", "portBytesDiscXceedQueFull"),
        ("CISCO-WAN-FR-PORT-MIB", "portBytesDiscXceedDEThresh"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortServiceQueueGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortServiceQueueGroup.setDescription("The collection of objects related to service queue on frame relay ports.")

ciscoWanFrPortsUsedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 1, 7)
)
ciscoWanFrPortsUsedGroup.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "frPortsUsedLineIndex"),
        ("CISCO-WAN-FR-PORT-MIB", "frPortsUsedLine"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortsUsedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanFrPortsUsedGroup.setDescription("The collection of objects related to information on DS0 time slots used in each DS1 line.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanFrPortCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 44, 2, 2, 1)
)
ciscoWanFrPortCompliance.setObjects(
      *(("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortConfGroup"),
        ("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortStateGroup"),
        ("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortStatsGroup"),
        ("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortSvcGroup"),
        ("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortDs0InDs1Group"),
        ("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortsUsedGroup"),
        ("CISCO-WAN-FR-PORT-MIB", "ciscoWanFrPortServiceQueueGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanFrPortCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanFrPortCompliance.setDescription("The compliance statement for objects related to Frame Relay Ports.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-FR-PORT-MIB",
    **{"frPortCnfPortGrp": frPortCnfPortGrp,
       "frPortCnfPortGrpTable": frPortCnfPortGrpTable,
       "frPortCnfPortGrpEntry": frPortCnfPortGrpEntry,
       "portNum": portNum,
       "portLineNum": portLineNum,
       "portRowStatus": portRowStatus,
       "portDs0ConfigBitMap": portDs0ConfigBitMap,
       "portDs0Speed": portDs0Speed,
       "portFlagsBetweenFrames": portFlagsBetweenFrames,
       "portEqueueServiceRatio": portEqueueServiceRatio,
       "portSpeed": portSpeed,
       "portAdmin": portAdmin,
       "portType": portType,
       "portSvcStatus": portSvcStatus,
       "portSvcInUse": portSvcInUse,
       "portSvcShareLcn": portSvcShareLcn,
       "portSvcLcnLow": portSvcLcnLow,
       "portSvcLcnHigh": portSvcLcnHigh,
       "portSvcDlciLow": portSvcDlciLow,
       "portSvcDlciHigh": portSvcDlciHigh,
       "portDeleteSvcs": portDeleteSvcs,
       "portIngrSvcBandW": portIngrSvcBandW,
       "portEgrSvcBandW": portEgrSvcBandW,
       "portBERTEnable": portBERTEnable,
       "portEnhancedSIW": portEnhancedSIW,
       "portM32EgrQueueThresh": portM32EgrQueueThresh,
       "portHeaderLen": portHeaderLen,
       "portFrameChkSumType": portFrameChkSumType,
       "portFileId": portFileId,
       "portOverSubEnable": portOverSubEnable,
       "portsUsedLine1": portsUsedLine1,
       "portsUsedLine2": portsUsedLine2,
       "portsUsedLine3": portsUsedLine3,
       "portsUsedLine4": portsUsedLine4,
       "portNextAvailable": portNextAvailable,
       "portsUsedLine5": portsUsedLine5,
       "portsUsedLine6": portsUsedLine6,
       "portsUsedLine7": portsUsedLine7,
       "portsUsedLine8": portsUsedLine8,
       "frPortsUsedLineGrpTable": frPortsUsedLineGrpTable,
       "frPortsUsedLineGrpEntry": frPortsUsedLineGrpEntry,
       "frPortsUsedLineIndex": frPortsUsedLineIndex,
       "frPortsUsedLine": frPortsUsedLine,
       "frPortServiceQueGrpTable": frPortServiceQueGrpTable,
       "frPortServiceQueGrpEntry": frPortServiceQueGrpEntry,
       "frServPortNum": frServPortNum,
       "portServiceQueueNo": portServiceQueueNo,
       "portEgresQDepth": portEgresQDepth,
       "portEgresECNThresh": portEgresECNThresh,
       "portEgresDEThresh": portEgresDEThresh,
       "portQBwInc": portQBwInc,
       "portBytesDiscXceedQueFull": portBytesDiscXceedQueFull,
       "portBytesDiscXceedDEThresh": portBytesDiscXceedDEThresh,
       "frPortCntPortGrp": frPortCntPortGrp,
       "frPortCntPortGrpTable": frPortCntPortGrpTable,
       "frPortCntPortGrpEntry": frPortCntPortGrpEntry,
       "cntPortNum": cntPortNum,
       "rcvPortFrames": rcvPortFrames,
       "rcvPortBytes": rcvPortBytes,
       "rcvPortFramesDE": rcvPortFramesDE,
       "rcvPortFramesFECN": rcvPortFramesFECN,
       "rcvPortFramesBECN": rcvPortFramesBECN,
       "rcvFramesDiscCRCError": rcvFramesDiscCRCError,
       "rcvFramesDiscAlignmentError": rcvFramesDiscAlignmentError,
       "rcvFramesDiscIllegalLen": rcvFramesDiscIllegalLen,
       "rcvFramesDiscIllegalHeader": rcvFramesDiscIllegalHeader,
       "rcvFramesAbort": rcvFramesAbort,
       "rcvFramesUnknownDLCI": rcvFramesUnknownDLCI,
       "rcvLastUnknownDLCI": rcvLastUnknownDLCI,
       "rcvPortFramesTaggedFECN": rcvPortFramesTaggedFECN,
       "rcvPortFramesTaggedBECN": rcvPortFramesTaggedBECN,
       "rcvPortFramesTaggedDE": rcvPortFramesTaggedDE,
       "rcvPortFramesDiscXceedDEThresh": rcvPortFramesDiscXceedDEThresh,
       "rcvPortKbpsAIR": rcvPortKbpsAIR,
       "rcvBufNotAvailable": rcvBufNotAvailable,
       "xmtPortFrames": xmtPortFrames,
       "xmtPortBytes": xmtPortBytes,
       "xmtPortFramesFECN": xmtPortFramesFECN,
       "xmtPortFramesBECN": xmtPortFramesBECN,
       "xmtPortFramesDiscXceedQDepth": xmtPortFramesDiscXceedQDepth,
       "xmtPortBytesDiscXceedQDepth": xmtPortBytesDiscXceedQDepth,
       "xmtPortFramesDuringLMIAlarm": xmtPortFramesDuringLMIAlarm,
       "xmtPortBytesDuringLMIAlarm": xmtPortBytesDuringLMIAlarm,
       "xmtFramesAbort": xmtFramesAbort,
       "xmtFramesUnderrun": xmtFramesUnderrun,
       "xmtPortKbpsAIR": xmtPortKbpsAIR,
       "xmtBufNotAvailable": xmtBufNotAvailable,
       "portClrButton": portClrButton,
       "rcvFramesDiscNoChan": rcvFramesDiscNoChan,
       "rcvFramesDiscOverrun": rcvFramesDiscOverrun,
       "rcvPortFramesDiscard": rcvPortFramesDiscard,
       "xmtPortFramesDE": xmtPortFramesDE,
       "xmtPortBytesDE": xmtPortBytesDE,
       "rcvPortBytesDE": rcvPortBytesDE,
       "xmtPortFramesDiscXceedDEThresh": xmtPortFramesDiscXceedDEThresh,
       "xmtPortBytesDiscXceedDEThresh": xmtPortBytesDiscXceedDEThresh,
       "rcvPortBytesDiscXceedDEThresh": rcvPortBytesDiscXceedDEThresh,
       "frPortStateGrp": frPortStateGrp,
       "frPortStateGrpTable": frPortStateGrpTable,
       "frPortStateGrpEntry": frPortStateGrpEntry,
       "statePortNum": statePortNum,
       "portState": portState,
       "portSignallingState": portSignallingState,
       "portOversubscribed": portOversubscribed,
       "portIngrPercentUtil": portIngrPercentUtil,
       "portEgrPercentUtil": portEgrPercentUtil,
       "ciscoWanFrPortMIB": ciscoWanFrPortMIB,
       "ciscoWanFrPortMIBConformance": ciscoWanFrPortMIBConformance,
       "ciscoWanFrPortMIBGroups": ciscoWanFrPortMIBGroups,
       "ciscoWanFrPortConfGroup": ciscoWanFrPortConfGroup,
       "ciscoWanFrPortSvcGroup": ciscoWanFrPortSvcGroup,
       "ciscoWanFrPortDs0InDs1Group": ciscoWanFrPortDs0InDs1Group,
       "ciscoWanFrPortStateGroup": ciscoWanFrPortStateGroup,
       "ciscoWanFrPortStatsGroup": ciscoWanFrPortStatsGroup,
       "ciscoWanFrPortServiceQueueGroup": ciscoWanFrPortServiceQueueGroup,
       "ciscoWanFrPortsUsedGroup": ciscoWanFrPortsUsedGroup,
       "ciscoWanFrPortMIBCompliances": ciscoWanFrPortMIBCompliances,
       "ciscoWanFrPortCompliance": ciscoWanFrPortCompliance}
)

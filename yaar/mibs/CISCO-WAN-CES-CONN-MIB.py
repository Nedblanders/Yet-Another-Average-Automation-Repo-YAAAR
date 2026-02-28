# SNMP MIB module (CISCO-WAN-CES-CONN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-CES-CONN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:01 2026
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

(cesmChan,
 circuitEmulation) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "cesmChan",
    "circuitEmulation")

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

ciscoWanCesConnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 42)
)
if mibBuilder.loadTexts:
    ciscoWanCesConnMIB.setRevisions(
        ("2002-09-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanCesConnMIB.setLastUpdated("200209180000Z")
if mibBuilder.loadTexts:
    ciscoWanCesConnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanCesConnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanCesConnMIB.setDescription("The MIB module to configure the Circuit Emulation connections in MGX82xx series products. Terminology: CES : Circuit Emulation Service. The CES defines a method of carrying a traffic from non-ATM telephony devices over an ATM cloud. The CES provides an interworking function(IWF) that allows the two protocols to communicate. channel , endpoint : channel and connection endpoint have same meaning and are used interchangebly. DAX Connection : Digital Access and Cross-connect connection is a connection where master and slave endpoints are with in the same MGX shelf. CAS : Channel Associated Signaling. This is in-band signaling. CCS : Common Channel Signaling. This is is out-of-band signaling.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CesmChanCnfGrp_ObjectIdentity = ObjectIdentity
cesmChanCnfGrp = _CesmChanCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1)
)
_CesmChanCnfGrpTable_Object = MibTable
cesmChanCnfGrpTable = _CesmChanCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cesmChanCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanCnfGrpTable.setDescription("This table contains the configuration information for connection endpoints.")
_CesmChanCnfGrpEntry_Object = MibTableRow
cesmChanCnfGrpEntry = _CesmChanCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1)
)
cesmChanCnfGrpEntry.setIndexNames(
    (0, "CISCO-WAN-CES-CONN-MIB", "cesCnfChanNum"),
)
if mibBuilder.loadTexts:
    cesmChanCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanCnfGrpEntry.setDescription("An entry in the cesmChanCnfGrpTable. The each entry corresponds to a connection endpoint identified by following objects: - cesCnfChanNum : Channel Number - cesChanPortNum: Logical Port Number - VPI/VCI value for local/remote endpoints - NSAP Addresses for local/remote endpoints.")


class _CesCnfChanNum_Type(Integer32):
    """Custom type cesCnfChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 2064),
    )


_CesCnfChanNum_Type.__name__ = "Integer32"
_CesCnfChanNum_Object = MibTableColumn
cesCnfChanNum = _CesCnfChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 1),
    _CesCnfChanNum_Type()
)
cesCnfChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesCnfChanNum.setStatus("current")
if mibBuilder.loadTexts:
    cesCnfChanNum.setDescription("This object identifies the channel number of the CESM channel. For CESM-4P the range is 16..19 (only for 4 entries). For CESM-8t1 the range is 16..192 For CESM-8e1 the range is 16..248. For CESM-T3/E3 the range is 16..16. For CESM-T1/E1/T3/E3, channel number starts from 35 in Release2.2.")


class _CesChanRowStatus_Type(Integer32):
    """Custom type cesChanRowStatus based on Integer32"""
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
        *(("add", 1),
          ("del", 2),
          ("mod", 3),
          ("outOfService", 4))
    )


_CesChanRowStatus_Type.__name__ = "Integer32"
_CesChanRowStatus_Object = MibTableColumn
cesChanRowStatus = _CesChanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 2),
    _CesChanRowStatus_Type()
)
cesChanRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesChanRowStatus.setDescription("This object is used to create,modify or delete an entry in the table. A row need to be created using 'add' option. When the row is successfully created, this object would be set to 'mod' by the agent. Following mandatory objects need to be specified for the successful creation of the row(both master and slave endpoints). cesConnServiceType cesVpcFlag cesMastership Following mandatory objects need to be specified for creation of master endpoint: cesRemoteVpi cesRemoteVci cesRemoteNSAP A row can be deleted by setting this object to 'delete'. A row can be modified by setting this object to 'mod'. When there is a need to administratively down the channel this object could be set to 'outOfService'. The channel could be made active by setting this object to 'mod'.")


class _CesMapPortNum_Type(Integer32):
    """Custom type cesMapPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CesMapPortNum_Type.__name__ = "Integer32"
_CesMapPortNum_Object = MibTableColumn
cesMapPortNum = _CesMapPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 3),
    _CesMapPortNum_Type()
)
cesMapPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesMapPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cesMapPortNum.setDescription("This object provides the mapping from CES channel number and physical line number. In case of CESM-4P this variable specifies the port number to which this channel is associated. Mappings are as follows: Port 1 - channel 16, 2-17, 3-18, 4-19 (it can take value from 1..4) In CESM-8 this variable gives mapping between logical channel and physical line number. In case of CESM-8P instead of this cesChanPortNum will be used to have the mapping between Channel and logical Port. In case of CESM-T3 it can be 1..1.")


class _CesMapVpi_Type(Integer32):
    """Custom type cesMapVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 14),
    )


_CesMapVpi_Type.__name__ = "Integer32"
_CesMapVpi_Object = MibTableColumn
cesMapVpi = _CesMapVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 4),
    _CesMapVpi_Type()
)
cesMapVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesMapVpi.setStatus("current")
if mibBuilder.loadTexts:
    cesMapVpi.setDescription("The value of this object is equal to the VPI used for the emulated circuit represented by this connection. In MGX8220( formerly AXIS) Implementaion slot number of the card will be used for this.")


class _CesMapVci_Type(Integer32):
    """Custom type cesMapVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(16, 2064),
    )


_CesMapVci_Type.__name__ = "Integer32"
_CesMapVci_Object = MibTableColumn
cesMapVci = _CesMapVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 5),
    _CesMapVci_Type()
)
cesMapVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesMapVci.setStatus("current")
if mibBuilder.loadTexts:
    cesMapVci.setDescription("This specifies VCI for emulated circuit represented by this VC. Our Implementation cesCnfChanNum will be used for this. In case of CESM-4P valid range is 16..19. In case of CESM-8P valid range is 32..279. In case of CESM-T3/E3 valid value is 32.")


class _CesCBRService_Type(Integer32):
    """Custom type cesCBRService based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unstructured", 1),
          ("structured", 2))
    )


_CesCBRService_Type.__name__ = "Integer32"
_CesCBRService_Object = MibTableColumn
cesCBRService = _CesCBRService_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 6),
    _CesCBRService_Type()
)
cesCBRService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesCBRService.setStatus("current")
if mibBuilder.loadTexts:
    cesCBRService.setDescription("This specifies data type supported by the CBR service. unstructured(1) : This is also known as 'clear channel'. This service utilizes the entire T1 bandwidth. The switch does not look into the T1, but simply reproduces a stream of bits with clocking from the receiving port to the target port. structured(2) : This is also known as channelized T1 or cross-connect. This provides emulation point-to-point fractional T1(Nx64) connections. This aloows the T1 to break into multiple DS-0 channels towards different destinations. More than one circuit(AAL1) entity will share the same physical T1 interface. To provide this service, AAL1 is capable of delineating repetitive fixed-size blocks of data. The card limitations: - CESM-4P supports only Unstructured mode. - CESM-8P supports both structured and unstructured mode for T1/E1 - CESM-8P supports unstructured mode for T3/E3 - CESM-T3 supports only unstructured mode.")


class _CesCBRClockMode_Type(Integer32):
    """Custom type cesCBRClockMode based on Integer32"""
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
        *(("synchronous", 1),
          ("srts", 2),
          ("adaptive", 3))
    )


_CesCBRClockMode_Type.__name__ = "Integer32"
_CesCBRClockMode_Object = MibTableColumn
cesCBRClockMode = _CesCBRClockMode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 7),
    _CesCBRClockMode_Type()
)
cesCBRClockMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesCBRClockMode.setStatus("current")
if mibBuilder.loadTexts:
    cesCBRClockMode.setDescription("This specifies clocking mode of the CBR service. synchronous(1) : The transmit clock frequency is produced by an external source. srts (2) : Synchronous Residual TimeStamp(SRTS) is an asnychronous clocking method. The SRTS measures the difference between the service clock(received on the CBR interface) and the network-wide reference clock. The difference is the Residual Time Stamp(RTS). The RTS is propogated to the remote end of the circuit in the AAL1 header. The receiving end reconstructs the clock by adjusting the reference clock by RTS value. adaptive(3) : In adaptive clocking, the source CES IWF simply sends data to the destination CES IWF. The destination CES IWF writes data to the segmentation and re-assembly(SAR) buffer reads it with local T1 service clock. The local (interface) service clock is determined from the actual CBR data received. Only synchronous(1) mode is supported in CESM-4P and CESM-T3.")


class _CesCas_Type(Integer32):
    """Custom type cesCas based on Integer32"""
    defaultValue = 1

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
              9)
        )
    )
    namedValues = NamedValues(
        *(("basic", 1),
          ("e1Cas", 2),
          ("ds1SfCas", 3),
          ("ds1EsfCas", 4),
          ("ccs", 5),
          ("conditionedE1Cas", 6),
          ("basicNoPointer", 7),
          ("ds1SfCasMF", 8),
          ("ds1EsfCasMF", 9))
    )


_CesCas_Type.__name__ = "Integer32"
_CesCas_Object = MibTableColumn
cesCas = _CesCas_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 8),
    _CesCas_Type()
)
cesCas.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesCas.setStatus("current")
if mibBuilder.loadTexts:
    cesCas.setDescription("This object specifies whether CAS bits are carried by the service. This also selects which AAL1 format should be used. The possible values are : basic(1) : for 1x64 connections, cells will be generated with a AAL1 pointer. While receiving, pointer will be expected in the incoming cells. ds1SfCas (3), ds1EsfCas (4): used when line level multiframe sync to be enabled. ccs(5) : Common Channel Signaling. This particular VC is carrying signaling information. This value is not supported in CESM-8T1E1. basicNoPointer(7): 1x64 basic connections without AAL1 pointer. This is to support CES-IS 2.0 compliance. In CESM-8T1/E1 all channels on a line should have the same value. The value basic(1) is applicable for cesCBRService value of unstructured(1). The CESM-4P and CESM-T3E3 cards support value basic(1) only.")


class _CesPartialFill_Type(Integer32):
    """Custom type cesPartialFill based on Integer32"""
    defaultValue = 47

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 47),
    )


_CesPartialFill_Type.__name__ = "Integer32"
_CesPartialFill_Object = MibTableColumn
cesPartialFill = _CesPartialFill_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 9),
    _CesPartialFill_Type()
)
cesPartialFill.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPartialFill.setStatus("current")
if mibBuilder.loadTexts:
    cesPartialFill.setDescription("Specifies the number of user octets per cell, if partial cell fill is used. 47 means partial fill disabled. Partial fill is not supported in CESM-4P Ranges for partial fill are: T1 struct 25 - 47 T1 unstruct 33 - 47 E1 struct 20 - 47 E1 unstruct 33 - 47 and partial fill for any channel should always exceed the number of time slots assigned to that channel.")


class _CesBufMaxSize_Type(Integer32):
    """Custom type cesBufMaxSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesBufMaxSize_Type.__name__ = "Integer32"
_CesBufMaxSize_Object = MibTableColumn
cesBufMaxSize = _CesBufMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 10),
    _CesBufMaxSize_Type()
)
cesBufMaxSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesBufMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cesBufMaxSize.setDescription("Specifies the maximum size in octets of egress buffer. CESM - 4P: Should be at least 0.6*CDVRxT for a T1 line and 0.7 * CDVRxT for a E1 line. 0 can be specified to internally compute the value Defaults for CESM-8T1E1 and CESM-T3E3 ------------------------------------- Default value of cesBufMaxSize is 0. Maximum value for CESM-8T1E1 and CESM-T3E3 ------------------------------------------- For T1 UDT and E1 UDT : 16224 bytes For T1 SDT : 384 * N bytes For E1 SDT : 417 * N bytes For T3 UDT and E3 UDT : 16224 bytes where N is the number of timeslots assigned in Nx64 connection. For T1-UDT and E1 UDT use N = 32 . Minimum value for CESM-8T1E1 and CESM-T3E3 ------------------------------------------- In CESM-8T1/E1 and CESM-T3E3 this object ( unit in bytes ) should be at least the greater of (1) CDVT in frames * 2 * N (2) ( CDVT in frames + number of frames in two cells ) * N where N is the number of timeslots assigned in Nx64 connection. For T1-UDT and E1-UDT use N = 32. ")


class _CesCDVRxT_Type(Integer32):
    """Custom type cesCDVRxT based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(125, 65535),
    )


_CesCDVRxT_Type.__name__ = "Integer32"
_CesCDVRxT_Object = MibTableColumn
cesCDVRxT = _CesCDVRxT_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 11),
    _CesCDVRxT_Type()
)
cesCDVRxT.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesCDVRxT.setStatus("current")
if mibBuilder.loadTexts:
    cesCDVRxT.setDescription("This object specifies maximum cell arrival jitter that the reassembly process will tolerate. In case of CESM-8P it should be in increment of 125 micro secs and Max limit are as follows. T1 = 24 ms E1 = 26 ms T3 = 1.447 ms and E3 = 1.884 ms. Default values in CESM-8T1/E1 and CESM-T3/E3.: For T1 and E1 , 1000 microsecs. For T3 and E3 , 1000 microsecs.")


class _CesCellLossIntegrationPeriod_Type(Integer32):
    """Custom type cesCellLossIntegrationPeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 65535),
    )


_CesCellLossIntegrationPeriod_Type.__name__ = "Integer32"
_CesCellLossIntegrationPeriod_Object = MibTableColumn
cesCellLossIntegrationPeriod = _CesCellLossIntegrationPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 12),
    _CesCellLossIntegrationPeriod_Type()
)
cesCellLossIntegrationPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesCellLossIntegrationPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cesCellLossIntegrationPeriod.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cesCellLossIntegrationPeriod.setDescription("This object specifies the cell loss integration period.")


class _CesChanLocRmtLpbkState_Type(Integer32):
    """Custom type cesChanLocRmtLpbkState based on Integer32"""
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


_CesChanLocRmtLpbkState_Type.__name__ = "Integer32"
_CesChanLocRmtLpbkState_Object = MibTableColumn
cesChanLocRmtLpbkState = _CesChanLocRmtLpbkState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 13),
    _CesChanLocRmtLpbkState_Type()
)
cesChanLocRmtLpbkState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanLocRmtLpbkState.setStatus("current")
if mibBuilder.loadTexts:
    cesChanLocRmtLpbkState.setDescription("Loopback on cellbus in egress direction.")


class _CesChanTestType_Type(Integer32):
    """Custom type cesChanTestType based on Integer32"""
    defaultValue = 3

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
        *(("testcon", 1),
          ("testdelay", 2),
          ("notest", 3),
          ("testconsti", 4),
          ("testdelaysti", 5))
    )


_CesChanTestType_Type.__name__ = "Integer32"
_CesChanTestType_Object = MibTableColumn
cesChanTestType = _CesChanTestType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 14),
    _CesChanTestType_Type()
)
cesChanTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanTestType.setStatus("current")
if mibBuilder.loadTexts:
    cesChanTestType.setDescription("This is the type of the test 1 = Test Continuity 2 = Test Delay 3 = no test is initated 4 = test continuity with sti cell format 5 = test delay with sti cell format ")


class _CesChanTestState_Type(Integer32):
    """Custom type cesChanTestState based on Integer32"""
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


_CesChanTestState_Type.__name__ = "Integer32"
_CesChanTestState_Object = MibTableColumn
cesChanTestState = _CesChanTestState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 15),
    _CesChanTestState_Type()
)
cesChanTestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesChanTestState.setStatus("current")
if mibBuilder.loadTexts:
    cesChanTestState.setDescription("This shows the state of the test 1 = Passed 2 = Failed 3 = In Progress 4 = Not In Progress ")


class _CesChanRTDResult_Type(Integer32):
    """Custom type cesChanRTDResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CesChanRTDResult_Type.__name__ = "Integer32"
_CesChanRTDResult_Object = MibTableColumn
cesChanRTDResult = _CesChanRTDResult_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 16),
    _CesChanRTDResult_Type()
)
cesChanRTDResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesChanRTDResult.setStatus("current")
if mibBuilder.loadTexts:
    cesChanRTDResult.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cesChanRTDResult.setDescription("This is round trip delay time.")


class _CesChanPortNum_Type(Integer32):
    """Custom type cesChanPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CesChanPortNum_Type.__name__ = "Integer32"
_CesChanPortNum_Object = MibTableColumn
cesChanPortNum = _CesChanPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 17),
    _CesChanPortNum_Type()
)
cesChanPortNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cesChanPortNum.setDescription("This object refers to the CES logical port on which channel is created. The value for this object must be same as the 'cesPortNum' object from cesmPortCnfGrpTable. This is a mandatory object for creating the channel.")


class _CesChanConnType_Type(Integer32):
    """Custom type cesChanConnType based on Integer32"""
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
        *(("pvc", 1),
          ("svc", 2),
          ("spvc", 3))
    )


_CesChanConnType_Type.__name__ = "Integer32"
_CesChanConnType_Object = MibTableColumn
cesChanConnType = _CesChanConnType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 18),
    _CesChanConnType_Type()
)
cesChanConnType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanConnType.setStatus("current")
if mibBuilder.loadTexts:
    cesChanConnType.setDescription("This object identifies the type of the connection. The possible values are : pvc(1) : Permanent Virtual Connection svc(2) : Switched Virtual Connection spvc(3) : Soft PVC Only applicable to CESM-8P and CESM-T3/E3. This object can be specified only during row creation.")


class _CesChanStrauSciNum_Type(Integer32):
    """Custom type cesChanStrauSciNum based on Integer32"""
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
        *(("nonStrauChannel", 1),
          ("sci1", 2),
          ("sci2", 3),
          ("sci3", 4),
          ("sci4", 5))
    )


_CesChanStrauSciNum_Type.__name__ = "Integer32"
_CesChanStrauSciNum_Object = MibTableColumn
cesChanStrauSciNum = _CesChanStrauSciNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 19),
    _CesChanStrauSciNum_Type()
)
cesChanStrauSciNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanStrauSciNum.setStatus("current")
if mibBuilder.loadTexts:
    cesChanStrauSciNum.setDescription("This indicates the type of connection. 1 = Normal Channel (nonStrauChannel(0) ) 2 = SCI 1 i.e bit 1 & 2 3 = SCI 2 i.e bit 3 & 4 4 = SCI 3 i.e bit 5 & 6 5 = SCI 4 i.e bit 7 & 8 Currently not supported in CESM-8 Not applicable for CESM-4 and CESM-T3/E3 ")


class _CesChanIdleDetEnable_Type(Integer32):
    """Custom type cesChanIdleDetEnable based on Integer32"""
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
        *(("disable", 1),
          ("enableOnhookDet", 2),
          ("enableIdlePatternDet", 3))
    )


_CesChanIdleDetEnable_Type.__name__ = "Integer32"
_CesChanIdleDetEnable_Object = MibTableColumn
cesChanIdleDetEnable = _CesChanIdleDetEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 20),
    _CesChanIdleDetEnable_Type()
)
cesChanIdleDetEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanIdleDetEnable.setStatus("current")
if mibBuilder.loadTexts:
    cesChanIdleDetEnable.setDescription("This indicates the type of Idle detection enabled disable(1) : Idle code detection is disabled. enableOnhookDet(2) : Enable Idle detection whenver it detects Onhook in ABCD bits(of T1 frame). The on hook code is configurable using 'cesChanOnhookCode' object. Applicable in structured mode. enableIdlePatternDet(3): Enable payload Idle code detection. Idle pattern is configurable through cesChanIdleSignalCode object. Only applicable to CESM-8T1/E1 and non strau channels.")


class _CesChanIdleSignalCode_Type(Integer32):
    """Custom type cesChanIdleSignalCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CesChanIdleSignalCode_Type.__name__ = "Integer32"
_CesChanIdleSignalCode_Object = MibTableColumn
cesChanIdleSignalCode = _CesChanIdleSignalCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 21),
    _CesChanIdleSignalCode_Type()
)
cesChanIdleSignalCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanIdleSignalCode.setStatus("current")
if mibBuilder.loadTexts:
    cesChanIdleSignalCode.setDescription("This object identifies the signal code to be sent. The value indicates the idle pattern in DS0 time slots. This object is applicable only when cesChanIdleDetEnable object is set to enableIdlePatternDet(3).")


class _CesChanIdleCodeIntgnPeriod_Type(Integer32):
    """Custom type cesChanIdleCodeIntgnPeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CesChanIdleCodeIntgnPeriod_Type.__name__ = "Integer32"
_CesChanIdleCodeIntgnPeriod_Object = MibTableColumn
cesChanIdleCodeIntgnPeriod = _CesChanIdleCodeIntgnPeriod_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 22),
    _CesChanIdleCodeIntgnPeriod_Type()
)
cesChanIdleCodeIntgnPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanIdleCodeIntgnPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cesChanIdleCodeIntgnPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cesChanIdleCodeIntgnPeriod.setDescription("This object indicates the Integration period in seconds This object is applicable only when cesChanIdleDetEnable is set to enableIdlePatternDet(3).")


class _CesChanOnhookCode_Type(Integer32):
    """Custom type cesChanOnhookCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CesChanOnhookCode_Type.__name__ = "Integer32"
_CesChanOnhookCode_Object = MibTableColumn
cesChanOnhookCode = _CesChanOnhookCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 23),
    _CesChanOnhookCode_Type()
)
cesChanOnhookCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanOnhookCode.setStatus("current")
if mibBuilder.loadTexts:
    cesChanOnhookCode.setDescription("This object identifies the on-hook code to be sent. This object is applicable only when cesChanIdleDetEnable object is set to enableOnhookDet(2). The value 0..3 is applicable for T1 with framing mode set to super frame(SF). The value 0..15 is applicable for T1 with framing mode set to Extended Super Frame(ESF)/E1 CAS. Only applicable for CESM-8T1/E1.")


class _CesChanConditionedData_Type(Integer32):
    """Custom type cesChanConditionedData based on Integer32"""
    defaultValue = 255

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CesChanConditionedData_Type.__name__ = "Integer32"
_CesChanConditionedData_Object = MibTableColumn
cesChanConditionedData = _CesChanConditionedData_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 24),
    _CesChanConditionedData_Type()
)
cesChanConditionedData.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesChanConditionedData.setStatus("current")
if mibBuilder.loadTexts:
    cesChanConditionedData.setDescription("This byte will indicate Idle data to be sent towards the line whenever channels goes in to Underrun Only applicable for CESM-8T1/E1.")


class _CesmChanExtTrgIdleSupp_Type(Integer32):
    """Custom type cesmChanExtTrgIdleSupp based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disablesuppression", 1),
          ("enableSuppresion", 2))
    )


_CesmChanExtTrgIdleSupp_Type.__name__ = "Integer32"
_CesmChanExtTrgIdleSupp_Object = MibTableColumn
cesmChanExtTrgIdleSupp = _CesmChanExtTrgIdleSupp_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 25),
    _CesmChanExtTrgIdleSupp_Type()
)
cesmChanExtTrgIdleSupp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmChanExtTrgIdleSupp.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanExtTrgIdleSupp.setDescription("This object is used for disabling/enabling idle suppression on the connection. This can be set by external signalling device. Only applicable to CESM-8T1/E1.")


class _CesmChanConditionedSigCode_Type(Integer32):
    """Custom type cesmChanConditionedSigCode based on Integer32"""
    defaultValue = 255

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CesmChanConditionedSigCode_Type.__name__ = "Integer32"
_CesmChanConditionedSigCode_Object = MibTableColumn
cesmChanConditionedSigCode = _CesmChanConditionedSigCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 26),
    _CesmChanConditionedSigCode_Type()
)
cesmChanConditionedSigCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmChanConditionedSigCode.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanConditionedSigCode.setDescription("This byte will indicate Signal code to be sent sent towards the line whenever channels goes in to Underrun Only applicable to CESM-8T1/E1.")


class _CesLocalVpi_Type(Integer32):
    """Custom type cesLocalVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesLocalVpi_Type.__name__ = "Integer32"
_CesLocalVpi_Object = MibTableColumn
cesLocalVpi = _CesLocalVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 27),
    _CesLocalVpi_Type()
)
cesLocalVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesLocalVpi.setStatus("current")
if mibBuilder.loadTexts:
    cesLocalVpi.setDescription("This object identifies the internal VPI assigned to a local endpoint, by the switch. The cesLocalVpi, cesLocalVci and cesLocalNSAP form a unique identifier for the local connection endpoint.")


class _CesLocalVci_Type(Integer32):
    """Custom type cesLocalVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesLocalVci_Type.__name__ = "Integer32"
_CesLocalVci_Object = MibTableColumn
cesLocalVci = _CesLocalVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 28),
    _CesLocalVci_Type()
)
cesLocalVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesLocalVci.setStatus("current")
if mibBuilder.loadTexts:
    cesLocalVci.setDescription("This object identifies the internal VCI assigned to a local endpoint, by the switch. The cesLocalVpi, cesLocalVci and cesLocalNSAP form a unique identifier for the local connection endpoint.")


class _CesLocalNSAP_Type(OctetString):
    """Custom type cesLocalNSAP based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CesLocalNSAP_Type.__name__ = "OctetString"
_CesLocalNSAP_Object = MibTableColumn
cesLocalNSAP = _CesLocalNSAP_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 29),
    _CesLocalNSAP_Type()
)
cesLocalNSAP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesLocalNSAP.setStatus("current")
if mibBuilder.loadTexts:
    cesLocalNSAP.setDescription("This object identifies the internal NSAP address assigned to local endpoint. The NSAP address is 20 bytes long and follows the format: - 13 bytes as prefix 2 bytes for Cisco ID, - 2 bytes for Cisco ID - 1 byte reserved - 3 bytes for logical interface (slot:1 bytes,port number:2 bytes) - 1 byte is for Selector (SEL).")


class _CesRemoteVpi_Type(Integer32):
    """Custom type cesRemoteVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesRemoteVpi_Type.__name__ = "Integer32"
_CesRemoteVpi_Object = MibTableColumn
cesRemoteVpi = _CesRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 30),
    _CesRemoteVpi_Type()
)
cesRemoteVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    cesRemoteVpi.setDescription("This object identifies the VPI value of the peer endpoint. The cesRemoteVpi, cesRemoteVci and the cesRemoteNSAP identify the peer endpoint(remote) in the networking domain. The value should be 0 for a DAX connection within the switch. This object can be set only during row creation.")


class _CesRemoteVci_Type(Integer32):
    """Custom type cesRemoteVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesRemoteVci_Type.__name__ = "Integer32"
_CesRemoteVci_Object = MibTableColumn
cesRemoteVci = _CesRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 31),
    _CesRemoteVci_Type()
)
cesRemoteVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    cesRemoteVci.setDescription("This object identifies the VCI value of the peer endpoint. The cesRemoteVpi, cesRemoteVci and the cesRemoteNSAP identify the peer endpoint(remote) in the networking domain. The value should be 0 for a DACS connection within the switch. This object can be set only during row creation.")


class _CesRemoteNSAP_Type(OctetString):
    """Custom type cesRemoteNSAP based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CesRemoteNSAP_Type.__name__ = "OctetString"
_CesRemoteNSAP_Object = MibTableColumn
cesRemoteNSAP = _CesRemoteNSAP_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 32),
    _CesRemoteNSAP_Type()
)
cesRemoteNSAP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesRemoteNSAP.setStatus("current")
if mibBuilder.loadTexts:
    cesRemoteNSAP.setDescription("This object identifies the NSAP address of the peer endpoint. The NSAP address is 20 bytes long and follows the format: - 13 bytes as prefix 2 bytes for Cisco ID, - 2 bytes for Cisco ID - 1 byte reserved - 3 bytes for logical interface (slot:1 bytes,port number:2 bytes) - 1 byte is for Selector(SEL).")


class _CesMastership_Type(Integer32):
    """Custom type cesMastership based on Integer32"""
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
          ("unkown", 3))
    )


_CesMastership_Type.__name__ = "Integer32"
_CesMastership_Object = MibTableColumn
cesMastership = _CesMastership_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 33),
    _CesMastership_Type()
)
cesMastership.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesMastership.setStatus("current")
if mibBuilder.loadTexts:
    cesMastership.setDescription("This is used by PXM to determine if this end point is master or slave, a new type unknown(3) is added to identify the SM in MGX8220(formerly AXIS) shelf and the SM in MGX8250 shelf. In MGX8220 shelf, user can create endpoints without specifying X/Y/P parameters. In MGX8250 shelf, the user can not add endpoint with value of this object set to unknown(3). This object can be set only during row creation.")


class _CesVpcFlag_Type(Integer32):
    """Custom type cesVpcFlag based on Integer32"""
    defaultValue = 2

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


_CesVpcFlag_Type.__name__ = "Integer32"
_CesVpcFlag_Object = MibTableColumn
cesVpcFlag = _CesVpcFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 34),
    _CesVpcFlag_Type()
)
cesVpcFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesVpcFlag.setStatus("current")
if mibBuilder.loadTexts:
    cesVpcFlag.setDescription("This represents the connection type, used for PXM to identify VPC/VCC but CESM card doesn't use it always set to vcc for CESM card.")


class _CesConnServiceType_Type(Integer32):
    """Custom type cesConnServiceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              4,
              5,
              6,
              7,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32)
        )
    )
    namedValues = NamedValues(
        *(("cbr", 1),
          ("vbr", 2),
          ("ubr", 4),
          ("atfr", 5),
          ("abrstd", 6),
          ("abrfst", 7),
          ("cbr1", 21),
          ("vbr1rt", 22),
          ("vbr2rt", 23),
          ("vbr3rt", 24),
          ("vbr1nrt", 25),
          ("vbr2nrt", 26),
          ("vbr3nrt", 27),
          ("ubr1", 28),
          ("ubr2", 29),
          ("stdabr", 30),
          ("cbr2", 31),
          ("cbr3", 32))
    )


_CesConnServiceType_Type.__name__ = "Integer32"
_CesConnServiceType_Object = MibTableColumn
cesConnServiceType = _CesConnServiceType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 35),
    _CesConnServiceType_Type()
)
cesConnServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesConnServiceType.setStatus("current")
if mibBuilder.loadTexts:
    cesConnServiceType.setDescription("This specifies the service type 1 ==> Constant Bit Rate 2 ==> Variable Bit Rate 3 ==> Not used 4 ==> Unspecified Bit Rate 5 ==> ATM frame relay 6 ==> standard ABR 7 ==> foresight ABR Note that the value of this object is used by PXM card. The default value is cbr1(21). The following types are being added for PNNI support and are based on UNI 4.0. cbr1 (21) - CBR.1 vbr1rt (22) - Real time VBR.1 vbr2rt (23) - Real time VBR.2 vbr3rt (24) - Real time VBR.3 vbr1nrt(25) - Non Real time VBR.1 vbr2nrt(26) - Non Real time VBR.2 vbr3nrt(27) - Non Real time VBR.3 ubr1 (28) - UBR.1 ubr2 (29) - UBR.2 stdabr (30) - TM 4.0 compliant standard ABR cbr2 (31) - CBR.2 cbr3 (32) - CBR.3 Note that for CESM, the only valid connection type for PNNI support is cbr1(21). Other enumerations have been added for the sake of consistency across Narrow-Band service modules. This object can be set only during row creation.")


class _CesRoutingPriority_Type(Integer32):
    """Custom type cesRoutingPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_CesRoutingPriority_Type.__name__ = "Integer32"
_CesRoutingPriority_Object = MibTableColumn
cesRoutingPriority = _CesRoutingPriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 36),
    _CesRoutingPriority_Type()
)
cesRoutingPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesRoutingPriority.setStatus("current")
if mibBuilder.loadTexts:
    cesRoutingPriority.setDescription("This is used by PXM to determine how important this connection is when selecting connections to route.")


class _CesMaxCost_Type(Integer32):
    """Custom type cesMaxCost based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CesMaxCost_Type.__name__ = "Integer32"
_CesMaxCost_Object = MibTableColumn
cesMaxCost = _CesMaxCost_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 37),
    _CesMaxCost_Type()
)
cesMaxCost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesMaxCost.setStatus("current")
if mibBuilder.loadTexts:
    cesMaxCost.setDescription("This object is used by the networking entity to select a route based on administrative weight of possible routes. It is related to Cost Based Routing. This is used by PXM so that it won't choose a path with a cost greater than this configured level. This is not necessary to be provided in the connection setup request, if not provided, the default value 255 will be used. When used with PAR controller the valid range is 1..65535 and the default value is 255. When used with PNNI controller the valid range is 1..2147483647 and the default value is 2147483647. ")


class _CesRestrictTrunkType_Type(Integer32):
    """Custom type cesRestrictTrunkType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noresriction", 1),
          ("terrestrialTrunk", 2),
          ("sateliteTrunk", 3))
    )


_CesRestrictTrunkType_Type.__name__ = "Integer32"
_CesRestrictTrunkType_Object = MibTableColumn
cesRestrictTrunkType = _CesRestrictTrunkType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 38),
    _CesRestrictTrunkType_Type()
)
cesRestrictTrunkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesRestrictTrunkType.setStatus("current")
if mibBuilder.loadTexts:
    cesRestrictTrunkType.setDescription("Restricted trunk type for routing, used by PXM. It specifies that the connection either cannot be routed over satelite trunks, or terrestrial trunks, or it can be on any type of trunk. It is not necessary to be provide in the connection setup request, the default value is noresriction(1).")
_CesConnPCR_Type = Integer32
_CesConnPCR_Object = MibTableColumn
cesConnPCR = _CesConnPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 39),
    _CesConnPCR_Type()
)
cesConnPCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesConnPCR.setStatus("current")
if mibBuilder.loadTexts:
    cesConnPCR.setDescription("This object identifies the Peak Cell Rate(PCR) value. If not provided during the row creation, the value will be computed as follows, For CESM-8T1/E1 - N * 64 Kbps , where N = Number of timeslots assigned to this channel. For CESM-T3, the value is 44736 Kbps For CESM-E3, the value is 34368 Kbps.")
_CesConnMCR_Type = Integer32
_CesConnMCR_Object = MibTableColumn
cesConnMCR = _CesConnMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 40),
    _CesConnMCR_Type()
)
cesConnMCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesConnMCR.setStatus("current")
if mibBuilder.loadTexts:
    cesConnMCR.setDescription("This object identifies the Minimum Cell Rate(MCR) value. If not provided during the row creation, the value will be computed as follows, For CESM-8T1/E1 - N * 64 Kbps , where N = Number of timeslots assigned to this channel. For CESM-T3, the value is 44736 Kbps For CESM-E3, the value is 34368 Kbps.")


class _CesConnPercentUtil_Type(Integer32):
    """Custom type cesConnPercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CesConnPercentUtil_Type.__name__ = "Integer32"
_CesConnPercentUtil_Object = MibTableColumn
cesConnPercentUtil = _CesConnPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 41),
    _CesConnPercentUtil_Type()
)
cesConnPercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesConnPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    cesConnPercentUtil.setDescription("This is the expected long-term utilization of the channel by theis end-point. For CESM-8T1/E1/T3/E3 , the value is 100%")
_CesmConnRemotePCR_Type = Integer32
_CesmConnRemotePCR_Object = MibTableColumn
cesmConnRemotePCR = _CesmConnRemotePCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 42),
    _CesmConnRemotePCR_Type()
)
cesmConnRemotePCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmConnRemotePCR.setStatus("current")
if mibBuilder.loadTexts:
    cesmConnRemotePCR.setDescription("The PCR value of the remote end. If not set, the value for this object is derived from the end point parameter.")
_CesmConnRemoteMCR_Type = Integer32
_CesmConnRemoteMCR_Object = MibTableColumn
cesmConnRemoteMCR = _CesmConnRemoteMCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 43),
    _CesmConnRemoteMCR_Type()
)
cesmConnRemoteMCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmConnRemoteMCR.setStatus("current")
if mibBuilder.loadTexts:
    cesmConnRemoteMCR.setDescription("The MCR value of the remote end. If not set, the value for this object is derived from the end point parameter.")


class _CesmConnRemotePercentUtil_Type(Integer32):
    """Custom type cesmConnRemotePercentUtil based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CesmConnRemotePercentUtil_Type.__name__ = "Integer32"
_CesmConnRemotePercentUtil_Object = MibTableColumn
cesmConnRemotePercentUtil = _CesmConnRemotePercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 44),
    _CesmConnRemotePercentUtil_Type()
)
cesmConnRemotePercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmConnRemotePercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    cesmConnRemotePercentUtil.setDescription("This is the expected long-term utilization of the channel by the other end-point.")


class _CesmConnForeSightEnable_Type(Integer32):
    """Custom type cesmConnForeSightEnable based on Integer32"""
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


_CesmConnForeSightEnable_Type.__name__ = "Integer32"
_CesmConnForeSightEnable_Object = MibTableColumn
cesmConnForeSightEnable = _CesmConnForeSightEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 45),
    _CesmConnForeSightEnable_Type()
)
cesmConnForeSightEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmConnForeSightEnable.setStatus("current")
if mibBuilder.loadTexts:
    cesmConnForeSightEnable.setDescription("This object is used by the controller(PAR/PNNI/TAG) to set up the Qbin for the connection. This is notapplicable to CESM-8T1/E1/T3/E3. ")


class _CesmConnFGCRAEnable_Type(Integer32):
    """Custom type cesmConnFGCRAEnable based on Integer32"""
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


_CesmConnFGCRAEnable_Type.__name__ = "Integer32"
_CesmConnFGCRAEnable_Object = MibTableColumn
cesmConnFGCRAEnable = _CesmConnFGCRAEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 46),
    _CesmConnFGCRAEnable_Type()
)
cesmConnFGCRAEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmConnFGCRAEnable.setStatus("current")
if mibBuilder.loadTexts:
    cesmConnFGCRAEnable.setDescription("enables/disables Frame based GCRA (early packet discard). This is not applicable to CESM-8T1/E1/T3/E3.")


class _CesmChanReroute_Type(Integer32):
    """Custom type cesmChanReroute based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("true", 1),
          ("false", 2))
    )


_CesmChanReroute_Type.__name__ = "Integer32"
_CesmChanReroute_Object = MibTableColumn
cesmChanReroute = _CesmChanReroute_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 47),
    _CesmChanReroute_Type()
)
cesmChanReroute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmChanReroute.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanReroute.setDescription("This is used by the administrator to trigger the re-routing of the connection. The rerouting takes effect, when this object is set to true(1). When set to false (2), no action is taken. A get on this object always returns false (2). This object is not applicable to MGX Release 1.x. ")


class _CesmConnAdminStatus_Type(Integer32):
    """Custom type cesmConnAdminStatus based on Integer32"""
    defaultValue = 2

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


_CesmConnAdminStatus_Type.__name__ = "Integer32"
_CesmConnAdminStatus_Object = MibTableColumn
cesmConnAdminStatus = _CesmConnAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 48),
    _CesmConnAdminStatus_Type()
)
cesmConnAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmConnAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesmConnAdminStatus.setDescription("This object specifies administrative status of the connection endpoint. This object is not applicable to MGX Release 1.x.")


class _CesmChanPrefRouteId_Type(Integer32):
    """Custom type cesmChanPrefRouteId based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CesmChanPrefRouteId_Type.__name__ = "Integer32"
_CesmChanPrefRouteId_Object = MibTableColumn
cesmChanPrefRouteId = _CesmChanPrefRouteId_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 49),
    _CesmChanPrefRouteId_Type()
)
cesmChanPrefRouteId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmChanPrefRouteId.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanPrefRouteId.setDescription("This object serves to to associate a preferred route with a connection. The value '0' means no preferred route is associated with this connection. Usage: - If the value of this set to 0, the object cesmChanDirectRoute is automatically set to FALSE by the switch. - The preferred route is defined in cwaPrefRouteConfTable object. ")


class _CesmChanDirectRoute_Type(TruthValue):
    """Custom type cesmChanDirectRoute based on TruthValue"""
    defaultValue = 2


_CesmChanDirectRoute_Type.__name__ = "TruthValue"
_CesmChanDirectRoute_Object = MibTableColumn
cesmChanDirectRoute = _CesmChanDirectRoute_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 1, 1, 50),
    _CesmChanDirectRoute_Type()
)
cesmChanDirectRoute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesmChanDirectRoute.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanDirectRoute.setDescription("This object serves to associate a prefer route as directed route (correspond to the prefer route object cesmChanPrefRouteId). A directed route specifies that the associated preferred route is the only permission route for the connection to take. Should the associated preferred route be unavailable, the connection is failed. The object is not applicable if there is no associated preferred route with the connection.")


class _CesmChanNumNextAvailable_Type(Integer32):
    """Custom type cesmChanNumNextAvailable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CesmChanNumNextAvailable_Type.__name__ = "Integer32"
_CesmChanNumNextAvailable_Object = MibScalar
cesmChanNumNextAvailable = _CesmChanNumNextAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 2, 1, 2),
    _CesmChanNumNextAvailable_Type()
)
cesmChanNumNextAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesmChanNumNextAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cesmChanNumNextAvailable.setDescription("This variable contains the next unused channel number of the possible 248. This number can be used in channel config table. cesChanNumNextAvailable gets updated whenever this number is used to create a new logical channel. Value 0 for this variable indicates that no more channels are available. In CESM 8-port card), the maximum number of values for this variable is 248 (i.e. 32 ..279). Only applicable to CESM-8T1/E1/T3/E3. ")
_CesmEndPtMapGrp_ObjectIdentity = ObjectIdentity
cesmEndPtMapGrp = _CesmEndPtMapGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 3)
)
_CesmEndPtMapGrpTable_Object = MibTable
cesmEndPtMapGrpTable = _CesmEndPtMapGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 3, 1)
)
if mibBuilder.loadTexts:
    cesmEndPtMapGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cesmEndPtMapGrpTable.setDescription("This is the Endpoint mapping table for CES connection.")
_CesmEndPtMapGrpEntry_Object = MibTableRow
cesmEndPtMapGrpEntry = _CesmEndPtMapGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 3, 1, 1)
)
cesmEndPtMapGrpEntry.setIndexNames(
    (0, "CISCO-WAN-CES-CONN-MIB", "cesEndPortNum"),
)
if mibBuilder.loadTexts:
    cesmEndPtMapGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesmEndPtMapGrpEntry.setDescription("An entry for cesmEndPtMapGrpEntry.")


class _CesEndPortNum_Type(Integer32):
    """Custom type cesEndPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CesEndPortNum_Type.__name__ = "Integer32"
_CesEndPortNum_Object = MibTableColumn
cesEndPortNum = _CesEndPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 3, 1, 1, 1),
    _CesEndPortNum_Type()
)
cesEndPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesEndPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cesEndPortNum.setDescription("This object identifies the CES logical port. The value for this object must be same as 'cesPortNum' object from cesmPortCnfGrpTable.")


class _CesEndChanNum_Type(Integer32):
    """Custom type cesEndChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(32, 2080),
    )


_CesEndChanNum_Type.__name__ = "Integer32"
_CesEndChanNum_Object = MibTableColumn
cesEndChanNum = _CesEndChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 3, 1, 1, 2),
    _CesEndChanNum_Type()
)
cesEndChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesEndChanNum.setStatus("current")
if mibBuilder.loadTexts:
    cesEndChanNum.setDescription("This object identifies the CES connection number. The value of this object is same as the value of 'cesCnfChanNum' object in cesmChanCnfGrpTable.")


class _CesEndLineNum_Type(Integer32):
    """Custom type cesEndLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CesEndLineNum_Type.__name__ = "Integer32"
_CesEndLineNum_Object = MibTableColumn
cesEndLineNum = _CesEndLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 3, 1, 1, 3),
    _CesEndLineNum_Type()
)
cesEndLineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesEndLineNum.setStatus("current")
if mibBuilder.loadTexts:
    cesEndLineNum.setDescription("This object identifies the physical line on which connection is provisioned. The value in this object object must match with the value specified in 'cesPortLineNum' for a given logical port(cesEndPortNum).")
_CiscoWanCesConnMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanCesConnMIBConformance = _CiscoWanCesConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2)
)
_CiscoWanCesConnMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanCesConnMIBGroups = _CiscoWanCesConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2, 1)
)
_CiscoWanCesConnMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanCesConnMIBCompliances = _CiscoWanCesConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2, 2)
)

# Managed Objects groups

ciscoWanCesConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2, 1, 1)
)
ciscoWanCesConnGroup.setObjects(
      *(("CISCO-WAN-CES-CONN-MIB", "cesCnfChanNum"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanRowStatus"),
        ("CISCO-WAN-CES-CONN-MIB", "cesMapPortNum"),
        ("CISCO-WAN-CES-CONN-MIB", "cesMapVpi"),
        ("CISCO-WAN-CES-CONN-MIB", "cesMapVci"),
        ("CISCO-WAN-CES-CONN-MIB", "cesCBRService"),
        ("CISCO-WAN-CES-CONN-MIB", "cesCBRClockMode"),
        ("CISCO-WAN-CES-CONN-MIB", "cesCas"),
        ("CISCO-WAN-CES-CONN-MIB", "cesPartialFill"),
        ("CISCO-WAN-CES-CONN-MIB", "cesBufMaxSize"),
        ("CISCO-WAN-CES-CONN-MIB", "cesCDVRxT"),
        ("CISCO-WAN-CES-CONN-MIB", "cesCellLossIntegrationPeriod"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanLocRmtLpbkState"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanTestType"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanTestState"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanRTDResult"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanPortNum"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanConnType"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanStrauSciNum"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanIdleDetEnable"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanIdleSignalCode"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanIdleCodeIntgnPeriod"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanOnhookCode"),
        ("CISCO-WAN-CES-CONN-MIB", "cesChanConditionedData"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmChanExtTrgIdleSupp"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmChanConditionedSigCode"),
        ("CISCO-WAN-CES-CONN-MIB", "cesLocalVpi"),
        ("CISCO-WAN-CES-CONN-MIB", "cesLocalVci"),
        ("CISCO-WAN-CES-CONN-MIB", "cesLocalNSAP"),
        ("CISCO-WAN-CES-CONN-MIB", "cesRemoteVpi"),
        ("CISCO-WAN-CES-CONN-MIB", "cesRemoteVci"),
        ("CISCO-WAN-CES-CONN-MIB", "cesRemoteNSAP"),
        ("CISCO-WAN-CES-CONN-MIB", "cesMastership"),
        ("CISCO-WAN-CES-CONN-MIB", "cesVpcFlag"),
        ("CISCO-WAN-CES-CONN-MIB", "cesConnServiceType"),
        ("CISCO-WAN-CES-CONN-MIB", "cesRoutingPriority"),
        ("CISCO-WAN-CES-CONN-MIB", "cesMaxCost"),
        ("CISCO-WAN-CES-CONN-MIB", "cesRestrictTrunkType"),
        ("CISCO-WAN-CES-CONN-MIB", "cesConnPCR"),
        ("CISCO-WAN-CES-CONN-MIB", "cesConnMCR"),
        ("CISCO-WAN-CES-CONN-MIB", "cesConnPercentUtil"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmConnRemotePCR"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmConnRemoteMCR"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmConnRemotePercentUtil"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmConnForeSightEnable"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmConnFGCRAEnable"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmChanReroute"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmConnAdminStatus"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmChanPrefRouteId"),
        ("CISCO-WAN-CES-CONN-MIB", "cesmChanDirectRoute"))
)
if mibBuilder.loadTexts:
    ciscoWanCesConnGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesConnGroup.setDescription("A collection of objects providing information applicable to CES Connections.")

ciscoWanCesConnEndptGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2, 1, 2)
)
ciscoWanCesConnEndptGroup.setObjects(
      *(("CISCO-WAN-CES-CONN-MIB", "cesEndPortNum"),
        ("CISCO-WAN-CES-CONN-MIB", "cesEndChanNum"),
        ("CISCO-WAN-CES-CONN-MIB", "cesEndLineNum"))
)
if mibBuilder.loadTexts:
    ciscoWanCesConnEndptGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesConnEndptGroup.setDescription("A collection of objects related to End Point mapping in circuit emulation connections.")

ciscoWanCesConnGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2, 1, 3)
)
ciscoWanCesConnGeneralGroup.setObjects(
    ("CISCO-WAN-CES-CONN-MIB", "cesmChanNumNextAvailable")
)
if mibBuilder.loadTexts:
    ciscoWanCesConnGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesConnGeneralGroup.setDescription("A collection of objects related to next available channeli number and next available VPI value of connections supported.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanCesConnCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 42, 2, 2, 1)
)
ciscoWanCesConnCompliance.setObjects(
      *(("CISCO-WAN-CES-CONN-MIB", "ciscoWanCesConnGroup"),
        ("CISCO-WAN-CES-CONN-MIB", "ciscoWanCesConnEndptGroup"),
        ("CISCO-WAN-CES-CONN-MIB", "ciscoWanCesConnGeneralGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanCesConnCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanCesConnCompliance.setDescription("The compliance statement for SNMP entities which support Frame realy connection MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-CES-CONN-MIB",
    **{"cesmChanCnfGrp": cesmChanCnfGrp,
       "cesmChanCnfGrpTable": cesmChanCnfGrpTable,
       "cesmChanCnfGrpEntry": cesmChanCnfGrpEntry,
       "cesCnfChanNum": cesCnfChanNum,
       "cesChanRowStatus": cesChanRowStatus,
       "cesMapPortNum": cesMapPortNum,
       "cesMapVpi": cesMapVpi,
       "cesMapVci": cesMapVci,
       "cesCBRService": cesCBRService,
       "cesCBRClockMode": cesCBRClockMode,
       "cesCas": cesCas,
       "cesPartialFill": cesPartialFill,
       "cesBufMaxSize": cesBufMaxSize,
       "cesCDVRxT": cesCDVRxT,
       "cesCellLossIntegrationPeriod": cesCellLossIntegrationPeriod,
       "cesChanLocRmtLpbkState": cesChanLocRmtLpbkState,
       "cesChanTestType": cesChanTestType,
       "cesChanTestState": cesChanTestState,
       "cesChanRTDResult": cesChanRTDResult,
       "cesChanPortNum": cesChanPortNum,
       "cesChanConnType": cesChanConnType,
       "cesChanStrauSciNum": cesChanStrauSciNum,
       "cesChanIdleDetEnable": cesChanIdleDetEnable,
       "cesChanIdleSignalCode": cesChanIdleSignalCode,
       "cesChanIdleCodeIntgnPeriod": cesChanIdleCodeIntgnPeriod,
       "cesChanOnhookCode": cesChanOnhookCode,
       "cesChanConditionedData": cesChanConditionedData,
       "cesmChanExtTrgIdleSupp": cesmChanExtTrgIdleSupp,
       "cesmChanConditionedSigCode": cesmChanConditionedSigCode,
       "cesLocalVpi": cesLocalVpi,
       "cesLocalVci": cesLocalVci,
       "cesLocalNSAP": cesLocalNSAP,
       "cesRemoteVpi": cesRemoteVpi,
       "cesRemoteVci": cesRemoteVci,
       "cesRemoteNSAP": cesRemoteNSAP,
       "cesMastership": cesMastership,
       "cesVpcFlag": cesVpcFlag,
       "cesConnServiceType": cesConnServiceType,
       "cesRoutingPriority": cesRoutingPriority,
       "cesMaxCost": cesMaxCost,
       "cesRestrictTrunkType": cesRestrictTrunkType,
       "cesConnPCR": cesConnPCR,
       "cesConnMCR": cesConnMCR,
       "cesConnPercentUtil": cesConnPercentUtil,
       "cesmConnRemotePCR": cesmConnRemotePCR,
       "cesmConnRemoteMCR": cesmConnRemoteMCR,
       "cesmConnRemotePercentUtil": cesmConnRemotePercentUtil,
       "cesmConnForeSightEnable": cesmConnForeSightEnable,
       "cesmConnFGCRAEnable": cesmConnFGCRAEnable,
       "cesmChanReroute": cesmChanReroute,
       "cesmConnAdminStatus": cesmConnAdminStatus,
       "cesmChanPrefRouteId": cesmChanPrefRouteId,
       "cesmChanDirectRoute": cesmChanDirectRoute,
       "cesmChanNumNextAvailable": cesmChanNumNextAvailable,
       "cesmEndPtMapGrp": cesmEndPtMapGrp,
       "cesmEndPtMapGrpTable": cesmEndPtMapGrpTable,
       "cesmEndPtMapGrpEntry": cesmEndPtMapGrpEntry,
       "cesEndPortNum": cesEndPortNum,
       "cesEndChanNum": cesEndChanNum,
       "cesEndLineNum": cesEndLineNum,
       "ciscoWanCesConnMIB": ciscoWanCesConnMIB,
       "ciscoWanCesConnMIBConformance": ciscoWanCesConnMIBConformance,
       "ciscoWanCesConnMIBGroups": ciscoWanCesConnMIBGroups,
       "ciscoWanCesConnGroup": ciscoWanCesConnGroup,
       "ciscoWanCesConnEndptGroup": ciscoWanCesConnEndptGroup,
       "ciscoWanCesConnGeneralGroup": ciscoWanCesConnGeneralGroup,
       "ciscoWanCesConnMIBCompliances": ciscoWanCesConnMIBCompliances,
       "ciscoWanCesConnCompliance": ciscoWanCesConnCompliance}
)

# SNMP MIB module (CISCO-VISM-CONN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-CONN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:11 2026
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

(vismChanCnfGrp,
 vismChanGrp) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "vismChanCnfGrp",
    "vismChanGrp")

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

ciscoVismConnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 86)
)
if mibBuilder.loadTexts:
    ciscoVismConnMIB.setRevisions(
        ("2004-05-03 00:00",
         "2004-03-09 00:00",
         "2004-02-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismConnMIB.setLastUpdated("200405030000Z")
if mibBuilder.loadTexts:
    ciscoVismConnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismConnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismConnMIB.setDescription("The MIB module to contains configuration and connection state information the VISM. For VoIP(Voice over IP) support, VISM needs one active AAL5 bearer PVC and one active AAL5 control PVC between the VISM card and the PXM. The redundant PVC feature is supported for AAL5 PVCs. Each redundant PVC pair has one active PVC and one standby PVC. There can be one AAL5 bearer redundant PVC pair and one AAL5 control redundant PVC pair. All PVCs are added on the ATM virtual port=1. For the AAL2 trunking application, there can be multiple AAL2 bearer PVCs. Also, AAL2 bearer PVC in this case, is between the two media gateways, instead of just between the VISM and the PXM. Up to 64 AAL2 bearer PVCs are supported for this application. Terminologies Used: PVC - Permanent Virtual Circuit OR Permanent Virtual Connection. SPVC - Soft Permanent Virtual Circuits. This is a PVC controlled by PNNI Controller. AAL - ATM Adaption Layer. PXM - Processor Switch Module. VC - Virtual Channel. CAC - Connection Admission Control. LCN - Logical Channel Number. VCI - Virtual Channel Identifier. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismChanCnfGrpTable_Object = MibTable
vismChanCnfGrpTable = _VismChanCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1)
)
if mibBuilder.loadTexts:
    vismChanCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCnfGrpTable.setDescription("The channel configuration table for voice traffic.")
_VismChanCnfGrpEntry_Object = MibTableRow
vismChanCnfGrpEntry = _VismChanCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1)
)
vismChanCnfGrpEntry.setIndexNames(
    (0, "CISCO-VISM-CONN-MIB", "vismCnfChanNum"),
)
if mibBuilder.loadTexts:
    vismChanCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCnfGrpEntry.setDescription("An entry for each voice channel. An entry is created when the vismChanRowStatus is set to 'add'. An entry is deleted when the vismChanRowStatus is set to 'del'. ")


class _VismCnfChanNum_Type(Integer32):
    """Custom type vismCnfChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismCnfChanNum_Type.__name__ = "Integer32"
_VismCnfChanNum_Object = MibTableColumn
vismCnfChanNum = _VismCnfChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 1),
    _VismCnfChanNum_Type()
)
vismCnfChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismCnfChanNum.setStatus("current")
if mibBuilder.loadTexts:
    vismCnfChanNum.setDescription("Logical Channel Number for the PVC.")


class _VismChanRowStatus_Type(Integer32):
    """Custom type vismChanRowStatus based on Integer32"""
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


_VismChanRowStatus_Type.__name__ = "Integer32"
_VismChanRowStatus_Object = MibTableColumn
vismChanRowStatus = _VismChanRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 2),
    _VismChanRowStatus_Type()
)
vismChanRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismChanRowStatus.setDescription("An entry is created by setting this object to 'add (1)' : Adds an entry to the table. 'mod (3)' : This is used to modify an existing entry. 'del (2)' : This is used to delete an existing. 'outOfService (4)': Setting this object to this value takes the channel out of service or brings the channel 'down (2)'. The channel can be brought 'up (1)' again by setting the object to 'mod (3)'. If there is redundant configuration for the channel, an active channel can be deleted only after locking the channel. ")


class _VismChanPortNum_Type(Integer32):
    """Custom type vismChanPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_VismChanPortNum_Type.__name__ = "Integer32"
_VismChanPortNum_Object = MibTableColumn
vismChanPortNum = _VismChanPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 3),
    _VismChanPortNum_Type()
)
vismChanPortNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanPortNum.setStatus("current")
if mibBuilder.loadTexts:
    vismChanPortNum.setDescription("This refers to the virtual port between VISM and PXM. This number is defaulted to the appropriate number for the shelf, in PXM1 the value is 1 and 255 for PXM1E. ")


class _VismChanLocRmtLpbkState_Type(Integer32):
    """Custom type vismChanLocRmtLpbkState based on Integer32"""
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


_VismChanLocRmtLpbkState_Type.__name__ = "Integer32"
_VismChanLocRmtLpbkState_Object = MibTableColumn
vismChanLocRmtLpbkState = _VismChanLocRmtLpbkState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 4),
    _VismChanLocRmtLpbkState_Type()
)
vismChanLocRmtLpbkState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanLocRmtLpbkState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanLocRmtLpbkState.setDescription("Loopback on cellbus in egress direction. 'enable (1)' : When you enable this option on a connection (channel) then all the cells that are coming from the network side would be looped back toward the network and all the frames coming from the user side would be dropped. 'disable (2)': disables the remote loopback for a channel. ")


class _VismChanTestType_Type(Integer32):
    """Custom type vismChanTestType based on Integer32"""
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


_VismChanTestType_Type.__name__ = "Integer32"
_VismChanTestType_Object = MibTableColumn
vismChanTestType = _VismChanTestType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 5),
    _VismChanTestType_Type()
)
vismChanTestType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanTestType.setStatus("current")
if mibBuilder.loadTexts:
    vismChanTestType.setDescription("This object specifies the channel test type on a voice channel connection. 'testcon (1)' : Test Continuity. 'testdelay (2)' : Test Delay. 'notest (3)' : No test, meant for GET only. ")


class _VismChanTestState_Type(Integer32):
    """Custom type vismChanTestState based on Integer32"""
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


_VismChanTestState_Type.__name__ = "Integer32"
_VismChanTestState_Object = MibTableColumn
vismChanTestState = _VismChanTestState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 6),
    _VismChanTestState_Type()
)
vismChanTestState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanTestState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanTestState.setDescription("This object identifies the state of the test in the object vismChanTestType. 'passed (1)' : Test passed. 'failed (2)' : Test failed. 'inprogress (3)' : Test is in progress. 'notinprogress (4)' : No test in progress. ")


class _VismChanRTDResult_Type(Integer32):
    """Custom type vismChanRTDResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismChanRTDResult_Type.__name__ = "Integer32"
_VismChanRTDResult_Object = MibTableColumn
vismChanRTDResult = _VismChanRTDResult_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 7),
    _VismChanRTDResult_Type()
)
vismChanRTDResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanRTDResult.setStatus("current")
if mibBuilder.loadTexts:
    vismChanRTDResult.setUnits("microseconds")
if mibBuilder.loadTexts:
    vismChanRTDResult.setDescription("This object identifies round trip delay. ")


class _VismChanPvcType_Type(Integer32):
    """Custom type vismChanPvcType based on Integer32"""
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
        *(("aal-5", 1),
          ("aal-2", 2),
          ("aal-1", 3))
    )


_VismChanPvcType_Type.__name__ = "Integer32"
_VismChanPvcType_Object = MibTableColumn
vismChanPvcType = _VismChanPvcType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 8),
    _VismChanPvcType_Type()
)
vismChanPvcType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanPvcType.setStatus("current")
if mibBuilder.loadTexts:
    vismChanPvcType.setDescription("This object identifies the PVC type. 'aal-5 (1)' - Indicates the PVC type is AAL5. 'aal-2 (2)' - Indicates the PVC type is AAL2. 'aal-1 (3)' - Indicates the PVC type is AAL1. ")


class _VismChanConnType_Type(Integer32):
    """Custom type vismChanConnType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            1
        )
    )
    namedValues = NamedValues(
        ("pvc", 1)
    )


_VismChanConnType_Type.__name__ = "Integer32"
_VismChanConnType_Object = MibTableColumn
vismChanConnType = _VismChanConnType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 9),
    _VismChanConnType_Type()
)
vismChanConnType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanConnType.setStatus("current")
if mibBuilder.loadTexts:
    vismChanConnType.setDescription("This object identifies the connection type. ")


class _VismLocalVpi_Type(Integer32):
    """Custom type vismLocalVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismLocalVpi_Type.__name__ = "Integer32"
_VismLocalVpi_Object = MibTableColumn
vismLocalVpi = _VismLocalVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 10),
    _VismLocalVpi_Type()
)
vismLocalVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLocalVpi.setStatus("current")
if mibBuilder.loadTexts:
    vismLocalVpi.setDescription("This object identifies local VPI, together with the local VCI and NSAP represents the local end point in this connection. GET on this object returns value 0. ")


class _VismLocalVci_Type(Integer32):
    """Custom type vismLocalVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismLocalVci_Type.__name__ = "Integer32"
_VismLocalVci_Object = MibTableColumn
vismLocalVci = _VismLocalVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 11),
    _VismLocalVci_Type()
)
vismLocalVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismLocalVci.setStatus("current")
if mibBuilder.loadTexts:
    vismLocalVci.setDescription("This object identifies local VCI, together with the local VPI and NSAP represents the local end point in this connection. GET on this object returns the vismCnfChanNum or LCN. ")


class _VismLocalNSAP_Type(OctetString):
    """Custom type vismLocalNSAP based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20


_VismLocalNSAP_Type.__name__ = "OctetString"
_VismLocalNSAP_Object = MibTableColumn
vismLocalNSAP = _VismLocalNSAP_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 12),
    _VismLocalNSAP_Type()
)
vismLocalNSAP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismLocalNSAP.setStatus("current")
if mibBuilder.loadTexts:
    vismLocalNSAP.setDescription("This object identifies the local NSAP address. The NSAP is 20 bytes binary and is encoded as follows: 13 bytes : for prefix(node name) 2 bytes : for Cisco ID 1 byte : Reserved 3 bytes : for logical interface: slot (1 byte) and port number (2 bytes), 1 byte : for SEL(Selector). ")


class _VismRemoteVpi_Type(Integer32):
    """Custom type vismRemoteVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismRemoteVpi_Type.__name__ = "Integer32"
_VismRemoteVpi_Object = MibTableColumn
vismRemoteVpi = _VismRemoteVpi_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 13),
    _VismRemoteVpi_Type()
)
vismRemoteVpi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRemoteVpi.setStatus("current")
if mibBuilder.loadTexts:
    vismRemoteVpi.setDescription("This object identifies the remote VPI, together with the remote VCI and NSAP represents the remote end point in this connection. This parameter is required only if vismMastership is set to 'master (1)'. ")


class _VismRemoteVci_Type(Integer32):
    """Custom type vismRemoteVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismRemoteVci_Type.__name__ = "Integer32"
_VismRemoteVci_Object = MibTableColumn
vismRemoteVci = _VismRemoteVci_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 14),
    _VismRemoteVci_Type()
)
vismRemoteVci.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRemoteVci.setStatus("current")
if mibBuilder.loadTexts:
    vismRemoteVci.setDescription("This object identifies the VCI, together with the remote VPI and NSAP represents the remote end point in this connection. This parameter is required only if vismMastership is set to 'master (1)'. ")


class _VismRemoteNSAP_Type(OctetString):
    """Custom type vismRemoteNSAP based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20


_VismRemoteNSAP_Type.__name__ = "OctetString"
_VismRemoteNSAP_Object = MibTableColumn
vismRemoteNSAP = _VismRemoteNSAP_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 15),
    _VismRemoteNSAP_Type()
)
vismRemoteNSAP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRemoteNSAP.setStatus("current")
if mibBuilder.loadTexts:
    vismRemoteNSAP.setDescription("This object identifies the remote NSAP address. The NSAP is 20 bytes binary and is encoded as follows: 13 bytes : for prefix(node name) 2 bytes : for Cisco ID 1 byte : Reserved 3 bytes : for logical interface: slot (1 byte) and port number (2 bytes), 1 byte : for SEL(Selector). This parameter is required only if vismMastership is set to 'master (1)'. This object contains the NSAP address of the cross-connect (PXM/AUSM). ")


class _VismMastership_Type(Integer32):
    """Custom type vismMastership based on Integer32"""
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
        *(("master", 1),
          ("slave", 2),
          ("unknown", 3))
    )


_VismMastership_Type.__name__ = "Integer32"
_VismMastership_Object = MibTableColumn
vismMastership = _VismMastership_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 16),
    _VismMastership_Type()
)
vismMastership.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismMastership.setStatus("current")
if mibBuilder.loadTexts:
    vismMastership.setDescription("'master (1)' : indicates the connection on the channel is a master. 'slave (2)' : indicates the connection on the channel is a slave. 'unknown (3)' : indicates the connection on the channel is unknown. ")


class _VismVpcFlag_Type(Integer32):
    """Custom type vismVpcFlag based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            2
        )
    )
    namedValues = NamedValues(
        ("vcc", 2)
    )


_VismVpcFlag_Type.__name__ = "Integer32"
_VismVpcFlag_Object = MibTableColumn
vismVpcFlag = _VismVpcFlag_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 17),
    _VismVpcFlag_Type()
)
vismVpcFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismVpcFlag.setStatus("current")
if mibBuilder.loadTexts:
    vismVpcFlag.setDescription("This object specifies the connection type which is used by PXM to setup connection.")


class _VismConnServiceType_Type(Integer32):
    """Custom type vismConnServiceType based on Integer32"""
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("cbr", 1),
          ("vbr-rt", 2),
          ("vbr-nrt", 3),
          ("vbr3-rt", 4),
          ("vbr2-rt", 5),
          ("vbr2-nrt", 6),
          ("vbr3-nrt", 7))
    )


_VismConnServiceType_Type.__name__ = "Integer32"
_VismConnServiceType_Object = MibTableColumn
vismConnServiceType = _VismConnServiceType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 18),
    _VismConnServiceType_Type()
)
vismConnServiceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnServiceType.setStatus("current")
if mibBuilder.loadTexts:
    vismConnServiceType.setDescription("This specifies the class of service or service type 'cbr (1)' : Constant Bit Rate. 'vbr-rt (2)' : Variable Bit Rate 1 (Real Time) although, VISM does not do any kind of traffic shaping, the PVC has to be specified as vbr-rt for PXM to treat the connection as a VBR1 connection. Variable Bit Rate is not currently supported. 'vbr-nrt (3)' : Variable Bit Rate 1 (non real time) the service type of the connection cannot be modified once the PVC is added. 'vbr3-rt (4)' : Variable Bit Rate 3 (Real Time) although, VISM does not do any kind of traffic shaping, the PVC has to be specified as vbr3-rt for PXM to treat the connection as a VBR3 connection. Variable Bit Rate is not currently supported. 'vbr2-rt (5)' : Variable Bit Rate 2 (Real Time) although, VISM does not do any kind of traffic shaping, the PVC has to be specified as 'vbr2-rt' for PXM to treat the connection as a VBR2 connection. Variable Bit Rate is not currently supported. 'vbr2-nrt (6)' : Variable Bit Rate 2 (non real time) the service type of the connection cannot be modified once the PVC is added. 'vbr3-nrt (7)' : Variable Bit Rate 3 (non real time) the service type of the connection cannot be modified once the PVC is added. ")


class _VismRoutingPriority_Type(Integer32):
    """Custom type vismRoutingPriority based on Integer32"""
    defaultValue = 8

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 15),
    )


_VismRoutingPriority_Type.__name__ = "Integer32"
_VismRoutingPriority_Object = MibTableColumn
vismRoutingPriority = _VismRoutingPriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 19),
    _VismRoutingPriority_Type()
)
vismRoutingPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRoutingPriority.setStatus("current")
if mibBuilder.loadTexts:
    vismRoutingPriority.setDescription("This object is used by PXM to determine how important this connection is when selecting connections to route. ")


class _VismMaxCost_Type(Integer32):
    """Custom type vismMaxCost based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismMaxCost_Type.__name__ = "Integer32"
_VismMaxCost_Object = MibTableColumn
vismMaxCost = _VismMaxCost_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 20),
    _VismMaxCost_Type()
)
vismMaxCost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismMaxCost.setStatus("current")
if mibBuilder.loadTexts:
    vismMaxCost.setDescription("Maximum allowed cost. It is related to Cost Based Routing. This is used by PXM so that it won't choose a path with a cost greater than this configured level. This is not necessary to be provided in the connection setup request. ")


class _VismRestrictTrunkType_Type(Integer32):
    """Custom type vismRestrictTrunkType based on Integer32"""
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
        *(("noresriction", 1),
          ("terrestrialTrunk", 2),
          ("sateliteTrunk", 3))
    )


_VismRestrictTrunkType_Type.__name__ = "Integer32"
_VismRestrictTrunkType_Object = MibTableColumn
vismRestrictTrunkType = _VismRestrictTrunkType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 21),
    _VismRestrictTrunkType_Type()
)
vismRestrictTrunkType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRestrictTrunkType.setStatus("current")
if mibBuilder.loadTexts:
    vismRestrictTrunkType.setDescription("This object specifies trunk type for routing, used by PXM. 'noresriction (1)' : No routing restriction, it can be done on any trunk. 'terrestrialTrunk (2)' : It specifies the connection be routed over terrestrial trunks. 'sateliteTrunk (3)' : It specifies the connection be routed over satellite trunks. ")


class _VismConnPCR_Type(Integer32):
    """Custom type vismConnPCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismConnPCR_Type.__name__ = "Integer32"
_VismConnPCR_Object = MibTableColumn
vismConnPCR = _VismConnPCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 22),
    _VismConnPCR_Type()
)
vismConnPCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnPCR.setStatus("current")
if mibBuilder.loadTexts:
    vismConnPCR.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismConnPCR.setDescription("This indicates bandwidth(Peak Cell Rate) in cells per second from the local end i.e in the ingress direction of the PVC. For AAL2 PVCs, the PCR to be specified has to be computed based on: a) The no. of channels multiplexed on an AAL2 PVC b) The Codec (Compression Algorithm) used. c) The VAD factor d) Partial fill factor. For a AAL2 bearer PVC, the max value is 60,000 cps on E1 card and 50,000 cps on T1 card, and for a signaling PVC, the max value is 400 cps. This parameter can not be changed when there are calls active on the PVC. For variable bit rate connections the minimum value of PCR is 15. ")


class _VismConnPercentUtil_Type(Integer32):
    """Custom type vismConnPercentUtil based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismConnPercentUtil_Type.__name__ = "Integer32"
_VismConnPercentUtil_Object = MibTableColumn
vismConnPercentUtil = _VismConnPercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 23),
    _VismConnPercentUtil_Type()
)
vismConnPercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnPercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    vismConnPercentUtil.setUnits("percentage")
if mibBuilder.loadTexts:
    vismConnPercentUtil.setDescription("This is the expected long-term utilization of the channel by this end-point. ")


class _VismConnRemotePCR_Type(Integer32):
    """Custom type vismConnRemotePCR based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismConnRemotePCR_Type.__name__ = "Integer32"
_VismConnRemotePCR_Object = MibTableColumn
vismConnRemotePCR = _VismConnRemotePCR_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 24),
    _VismConnRemotePCR_Type()
)
vismConnRemotePCR.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnRemotePCR.setStatus("current")
if mibBuilder.loadTexts:
    vismConnRemotePCR.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismConnRemotePCR.setDescription("This object indicates bandwidth(Peak Cell Rate) from the other end i.e in the egress direction of the PVC. ")


class _VismConnRemotePercentUtil_Type(Integer32):
    """Custom type vismConnRemotePercentUtil based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_VismConnRemotePercentUtil_Type.__name__ = "Integer32"
_VismConnRemotePercentUtil_Object = MibTableColumn
vismConnRemotePercentUtil = _VismConnRemotePercentUtil_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 25),
    _VismConnRemotePercentUtil_Type()
)
vismConnRemotePercentUtil.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnRemotePercentUtil.setStatus("current")
if mibBuilder.loadTexts:
    vismConnRemotePercentUtil.setUnits("percentage")
if mibBuilder.loadTexts:
    vismConnRemotePercentUtil.setDescription("This is the expected long-term utilization of the channel by the other end-point. ")


class _VismChanProtection_Type(Integer32):
    """Custom type vismChanProtection based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("protected", 1),
          ("unprotected", 2))
    )


_VismChanProtection_Type.__name__ = "Integer32"
_VismChanProtection_Object = MibTableColumn
vismChanProtection = _VismChanProtection_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 26),
    _VismChanProtection_Type()
)
vismChanProtection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanProtection.setStatus("current")
if mibBuilder.loadTexts:
    vismChanProtection.setDescription("This object is used to configure a PVC protection group (or redundant group) with the PVCs protecting each other. Currently only two PVCs are supported in a protection group. One of them is primary and the other one is secondary. This is intended for PVCs designated to carry control traffic and needs to be protected. However the same PVC may also be used to carry VoIP bearer traffic or other traffic. Channels that are 'protected (1)' share the following characteristics: 1. They are monitored for their health (including emission of traps in case of state changes). 2. An active channel is protected by another protected channel which is standby. This means when an active channel fails, switchover to another channel will happen if one is available. 3. It is also possible to do a forced switchover (through locking). Even in the case of forced switchover, switchover to another channel, which is in standby, will happen. 4. Channels may be locked to force switchover and/or to take the channel out of service in a graceful fashion. This object takes the default value of 'unprotected (2)' during the creation of the table entry. Once the primary and secondary channels have been created as 'unprotected (2)' channels, they can be 'protected (1)' by doing a SET on the primary channel by specifying the vismChanProtection as protected and by specifying the vismChanFallbackLcn as the LCN number of the secondary channel. The sequence of operations for setting up the 'protection (1)' group is: step 1: Add primary channel as unprotected step 2: Add secondary channel as unprotected. The PCR value for the secondary should be the same as that of the primary. step 3: Do a SET on the primary channel with vismChanProtection set to 'protected (1)' and vismChanFallbackLcn set to the LCN number of the secondary channel. This operation sets-up the protection group. The primary channel becomes active and the secondary channel becomes standby. Please note that all the CAC related parameters for the both the PVCs in the protecting group should be same. In other words the vismChanCacMaster, vismChanCarrierLossPolicy, vismChanCacRejectionPolicy, VAD tolerance etc.. should have the same value for the PVCs that are protecting each other, else the set request to protect two channels will be rejected. Once the protection group is setup, if the active channel fails, it automatically switches over to the standby. The standby channel then becomes active. The channels can be removed from the protection group by setting this object to unprotected. Deletion of a 'protected (1)' channel is not allowed. Channels have to be removed from the protection group first before deleting. The sequence of operations for deleting 'protected (1)' channels are: step 1: Remove the channels from the protection group by setting vismChanProtection to unprotected. step 2: Delete secondary channel. step 3: Delete primary channel. ")


class _VismChanPreference_Type(Integer32):
    """Custom type vismChanPreference based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("secondary", 2))
    )


_VismChanPreference_Type.__name__ = "Integer32"
_VismChanPreference_Object = MibTableColumn
vismChanPreference = _VismChanPreference_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 27),
    _VismChanPreference_Type()
)
vismChanPreference.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanPreference.setStatus("current")
if mibBuilder.loadTexts:
    vismChanPreference.setDescription("This object is used to identify a PVC as primary or secondary. The primary PVC should be added before the secondary. Similarly secondary should be deleted before deleting the primary. When the protection group is setup, the primary becomes active and secondary becomes standby. The distinction of 'primary (1)' and 'secondary(2)' is meaningful only if the PVC is 'protected (1)'. ")


class _VismChanActivityState_Type(Integer32):
    """Custom type vismChanActivityState based on Integer32"""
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
        *(("active", 1),
          ("standby", 2),
          ("failed", 3),
          ("unknown", 4))
    )


_VismChanActivityState_Type.__name__ = "Integer32"
_VismChanActivityState_Object = MibTableColumn
vismChanActivityState = _VismChanActivityState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 28),
    _VismChanActivityState_Type()
)
vismChanActivityState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanActivityState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanActivityState.setDescription("Indicates whether the PVC is currently used to carry IP traffic or not, and whether it has failed. The possible states are: 'active (1)' : Channel is healthy and is currently designated to carry IP traffic. A channel can only be active if it is also unlocked. 'standby (2)' : Channel is healthy but not designated to carry IP traffic. Switchover to this channel is allowed. 'failed (3)' : Channel is unable to carry any traffic. 'unknown (4)' : Channel is unprotected and hence health of the channel is not monitored. The default value upon creation of the row will be 'standby (2)' for a protected channel and 'unknown (4)' for an unprotected channel. VISM may then transition a 'protected (1)' channel to active if it determines that this channel should be the one carrying the traffic. ")


class _VismChanLockingState_Type(Integer32):
    """Custom type vismChanLockingState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unlock", 1),
          ("lock", 2))
    )


_VismChanLockingState_Type.__name__ = "Integer32"
_VismChanLockingState_Object = MibTableColumn
vismChanLockingState = _VismChanLockingState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 29),
    _VismChanLockingState_Type()
)
vismChanLockingState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanLockingState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanLockingState.setDescription("This object is used to control the switchover of protected channels. 'unlock (1)' : Transition state to unlock. A channel which is in lock state has to be brought to 'unlock (1)' state for it to be available for switchover. Whether a switchover to a channel is allowed or not is dependent on both vismChanActivityState and vismChanLockingState. A switchover is allowed if its vismChanActivityState is standby and its vismChanLockingState is unlock. Changing the vismChanLockingState to unlock does not cause a change in the vismChanActivityState. A channel which is in unlock state may carry traffic depending on its activity state (active or standby). 'lock (2)' : Transition state to 'lock (2)'. If the activity state is active, it transitions to standby and a switchover occurs to another channel which is standby and 'unlocked (1)'. When a channel is in 'lock (2)' state, switchover to this channel is not allowed. A channel which is in 'lock (2)' state, is always in either standby or failed state. Hence it will not carry any traffic. Switchover to a channel which is in 'lock (2)' state is not allowed. This object can be set to 'locked (2)' to force a switchover and/or to perform maintenance operations related to that channel. A channel that is 'unprotected' will always be in 'unlock (1)' state. It can not be set to 'lock (2)' state. ")


class _VismChanScrIngress_Type(Integer32):
    """Custom type vismChanScrIngress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismChanScrIngress_Type.__name__ = "Integer32"
_VismChanScrIngress_Object = MibTableColumn
vismChanScrIngress = _VismChanScrIngress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 30),
    _VismChanScrIngress_Type()
)
vismChanScrIngress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanScrIngress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanScrIngress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanScrIngress.setDescription("This object identifies the SCR (Sustained Cell Rate) for the PVC in the ingress direction. SCR is used for vbr connection types only. Traffic shaping is not done on the VISM card, this value is useful for setting up the parameters for the end-to-end PVC. This value is expressed in units of cells per second. If the user provides a value that is greater than vismConnPCR then the SET request will be rejected. For vbr connections the allowed range of values of SCR is from 15 - PCR. ")


class _VismChanMbsIngress_Type(Integer32):
    """Custom type vismChanMbsIngress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismChanMbsIngress_Type.__name__ = "Integer32"
_VismChanMbsIngress_Object = MibTableColumn
vismChanMbsIngress = _VismChanMbsIngress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 31),
    _VismChanMbsIngress_Type()
)
vismChanMbsIngress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanMbsIngress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanMbsIngress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanMbsIngress.setDescription("This object defines the MBS (Max. Burst Size). This object is meaningful for VBR connections only. This object defines the MBS value for the ingress direction of the PVC. The MBS value cannot be greater than 10 times vismChanScrIngress value. ")


class _VismChanClrIngress_Type(Integer32):
    """Custom type vismChanClrIngress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismChanClrIngress_Type.__name__ = "Integer32"
_VismChanClrIngress_Object = MibTableColumn
vismChanClrIngress = _VismChanClrIngress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 32),
    _VismChanClrIngress_Type()
)
vismChanClrIngress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanClrIngress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanClrIngress.setDescription("This object defines the CLR (Cell Loss Ratio) for the PVC in ingress direction. This field is also meaningful for VBR connections only. ")


class _VismChanCdvt_Type(Integer32):
    """Custom type vismChanCdvt based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_VismChanCdvt_Type.__name__ = "Integer32"
_VismChanCdvt_Object = MibTableColumn
vismChanCdvt = _VismChanCdvt_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 33),
    _VismChanCdvt_Type()
)
vismChanCdvt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanCdvt.setStatus("current")
if mibBuilder.loadTexts:
    vismChanCdvt.setDescription("This object defines the CDVT (Cell Delay Variation Tolerance) for the connection. CDVT is useful for determining the playout buffer size in the DSPs. This object is applicable only in AAL1 adaptation. For AAL2, the equivalent of this parameter, known as PDVT (Packet Delay Variation Tolerance) is internally derived. ")


class _VismConnPCREgress_Type(Integer32):
    """Custom type vismConnPCREgress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismConnPCREgress_Type.__name__ = "Integer32"
_VismConnPCREgress_Object = MibTableColumn
vismConnPCREgress = _VismConnPCREgress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 34),
    _VismConnPCREgress_Type()
)
vismConnPCREgress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnPCREgress.setStatus("current")
if mibBuilder.loadTexts:
    vismConnPCREgress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismConnPCREgress.setDescription("This object defines the PCR (Peak Cell Rate) for the PVC in egress direction. PCR is applicable to all connection service types ie. CBR, RT-VBR and nRT-VBR. ")


class _VismChanScrEgress_Type(Integer32):
    """Custom type vismChanScrEgress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismChanScrEgress_Type.__name__ = "Integer32"
_VismChanScrEgress_Object = MibTableColumn
vismChanScrEgress = _VismChanScrEgress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 35),
    _VismChanScrEgress_Type()
)
vismChanScrEgress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanScrEgress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanScrEgress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanScrEgress.setDescription("This object defines the SCR (Sustained Cell Rate) for the PVC in the egress direction. SCR is used for VBR connection types only. No traffic shaping is done on the VISM card, this value is useful for setting up the parameters for the end-to-end PVC. ")


class _VismChanMbsEgress_Type(Integer32):
    """Custom type vismChanMbsEgress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismChanMbsEgress_Type.__name__ = "Integer32"
_VismChanMbsEgress_Object = MibTableColumn
vismChanMbsEgress = _VismChanMbsEgress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 36),
    _VismChanMbsEgress_Type()
)
vismChanMbsEgress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanMbsEgress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanMbsEgress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanMbsEgress.setDescription("This object defines the MBS (Max. Burst Size) for a PVC in egress direction. This object is meaningful for VBR connections only. ")


class _VismChanClrEgress_Type(Integer32):
    """Custom type vismChanClrEgress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismChanClrEgress_Type.__name__ = "Integer32"
_VismChanClrEgress_Object = MibTableColumn
vismChanClrEgress = _VismChanClrEgress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 37),
    _VismChanClrEgress_Type()
)
vismChanClrEgress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanClrEgress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanClrEgress.setDescription("This object defines the CLR (Cell Loss Ratio) for the PVC in egress direction. This field is also meaningful for VBR connections only. ")


class _VismChanApplication_Type(Integer32):
    """Custom type vismChanApplication based on Integer32"""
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
        *(("control", 1),
          ("bearer", 2),
          ("signaling", 3))
    )


_VismChanApplication_Type.__name__ = "Integer32"
_VismChanApplication_Object = MibTableColumn
vismChanApplication = _VismChanApplication_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 38),
    _VismChanApplication_Type()
)
vismChanApplication.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanApplication.setStatus("current")
if mibBuilder.loadTexts:
    vismChanApplication.setDescription("This object defines the application that the LCN is used for. There are 4 types of PVCs known so far: 'control (1)' : Control PVC used for carrying control traffic only (XGCP packets). 'bearer (2)' : Bearer PVC, used for carrying voice payload traffic only. 'signaling(3)' : Signaling PVC, used for carrying the signaling protocol messages. ")


class _VismChanFallbackLcn_Type(Integer32):
    """Custom type vismChanFallbackLcn based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismChanFallbackLcn_Type.__name__ = "Integer32"
_VismChanFallbackLcn_Object = MibTableColumn
vismChanFallbackLcn = _VismChanFallbackLcn_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 39),
    _VismChanFallbackLcn_Type()
)
vismChanFallbackLcn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanFallbackLcn.setStatus("current")
if mibBuilder.loadTexts:
    vismChanFallbackLcn.setDescription("This object defines the LCN to be used as a fallback mechanism, in case the primary PVC fails. This is applicable if the PVC is configured for redundancy. The redundancy is applicable for both applications i.e control PVC and bearer PVC. This object is applicable only if the vismChanProtection is set to 'protected'. It is mandatory if the PVC is protected. ")


class _VismChanReroute_Type(TruthValue):
    """Custom type vismChanReroute based on TruthValue"""
    defaultValue = 2


_VismChanReroute_Type.__name__ = "TruthValue"
_VismChanReroute_Object = MibTableColumn
vismChanReroute = _VismChanReroute_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 40),
    _VismChanReroute_Type()
)
vismChanReroute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanReroute.setStatus("current")
if mibBuilder.loadTexts:
    vismChanReroute.setDescription("This is used by the administrator to trigger the re-routing of the connection. The re-routing takes effect, when this object is set to 'true (1)'. When set to 'false (2)', no action is taken. A get on this object always returns 'false (2)'. ")


class _VismFarEndAddressType_Type(Integer32):
    """Custom type vismFarEndAddressType based on Integer32"""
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
        *(("notapplicable", 1),
          ("nsap", 2),
          ("e164", 3),
          ("gwid", 4),
          ("unspecified", 5))
    )


_VismFarEndAddressType_Type.__name__ = "Integer32"
_VismFarEndAddressType_Object = MibTableColumn
vismFarEndAddressType = _VismFarEndAddressType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 41),
    _VismFarEndAddressType_Type()
)
vismFarEndAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismFarEndAddressType.setStatus("current")
if mibBuilder.loadTexts:
    vismFarEndAddressType.setDescription("The address type can be one of five types: NSAP, E164, GWID, notapplicable or unspecified. It determines which object contains the scope for the VCCI, i.e. whether the VCCI needs to be unique relative to NSAP, E164 address or GWID. 'notApplicable (1)' : no valid addresses are required and no validation of VCCI uniqueness for a remote address is performed. 'nsap (2)' : object vismFarEndNSAPAddress contains the address. 'e164 (3)' : object vismFarEndE164Address contains the address. 'gwid (4)' : object vismFarEndGWIDAddress contains the address. 'unspecified (5)' : no valid addresses are required but VCCI needs to be unique. While this object is writeable, it is recommended not to change the value of this object once it has been created. However, upon modification to any value other than notapplicable, it will be ensured that the resulting combination of VCCI and remote address is unique. Requests that would result in a non-unique combination will be rejected. If the vismFarEndAddressType is one of 'nsap', 'e164' or 'gwid', the far end address has to be specified. ")


class _VismFarEndE164Address_Type(DisplayString):
    """Custom type vismFarEndE164Address based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 15),
    )


_VismFarEndE164Address_Type.__name__ = "DisplayString"
_VismFarEndE164Address_Object = MibTableColumn
vismFarEndE164Address = _VismFarEndE164Address_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 42),
    _VismFarEndE164Address_Type()
)
vismFarEndE164Address.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismFarEndE164Address.setStatus("current")
if mibBuilder.loadTexts:
    vismFarEndE164Address.setDescription("The E.164 address of the far end peer. The address is expressed as decimal numbers with up to 15 digits. If the vismFarEndAddressType is different from e164, this object is not applicable and it should be ignored. This object serves as the scope for VCCI identifiers (vismVCCI), if vismFarEndAddressType is equal to e164. In that case, the combination of (vismFarEndE164Address, vismVCCI) will always be unique for any given agent. It thus constitutes a label denoting the scope for a VCCI address space; it has no purpose otherwise. While this object is writeable, it is recommended not to change the value of this object once it has been created. However, upon modification, it will be ensured that the resulting combination of VCCI and remote E164 address is unique (as long as the remote address type is E164). Requests that would result in a non-unique combination will be rejected. Beyond this, there are no other integrity constraints that will be enforced for this object. This includes network-level consistency with the actual address of the remote peer. The value of this object cannot be modified when there are active calls on this PVC. The valid characters allowed are '0..9'. ")


class _VismFarEndGWIDAddress_Type(DisplayString):
    """Custom type vismFarEndGWIDAddress based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_VismFarEndGWIDAddress_Type.__name__ = "DisplayString"
_VismFarEndGWIDAddress_Object = MibTableColumn
vismFarEndGWIDAddress = _VismFarEndGWIDAddress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 43),
    _VismFarEndGWIDAddress_Type()
)
vismFarEndGWIDAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismFarEndGWIDAddress.setStatus("current")
if mibBuilder.loadTexts:
    vismFarEndGWIDAddress.setDescription("The gateway ID of the far end peer. The address is expressed as ASCII characters. If the vismFarEndAddressType is different from gwid(4), this object is not applicable and it should be ignored. This object serves as the scope for VCCI identifiers (vismVCCI) if vismFarEndAddressType is equal to gwid(4). In that case, the combination of (vismFarEndGWIDAddress, vismVCCI) will always be unique for any given agent. It thus constitutes a label denoting the scope for a VCCI address space; it has no purpose otherwise. While this object is writeable, it is recommended not to change the value of this object once it has been created. However, upon modification, it will be ensured that the resulting combination of VCCI and far end GWID address is unique (as long as the vismFarEndAddress type is GWID). Requests that would result in a non-unique combination will be rejected. Beyond this, there are no other integrity constraints that will be enforced for this object. This includes network-level consistency with the actual address of the remote peer. The value of this object cannot be modified when there are active calls on this PVC. All ASCII characters are allowed by this object. ")


class _VismFarEndNSAPAddress_Type(OctetString):
    """Custom type vismFarEndNSAPAddress based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(20, 20),
    )
    fixed_length = 20


_VismFarEndNSAPAddress_Type.__name__ = "OctetString"
_VismFarEndNSAPAddress_Object = MibTableColumn
vismFarEndNSAPAddress = _VismFarEndNSAPAddress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 44),
    _VismFarEndNSAPAddress_Type()
)
vismFarEndNSAPAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismFarEndNSAPAddress.setStatus("current")
if mibBuilder.loadTexts:
    vismFarEndNSAPAddress.setDescription("This object contains the 20 byte NSAP address of the far end peer. If the vismFarEndAddressType is different from 'nsap', this object is not applicable and it should be ignored. This object serves as the scope for VCCI identifiers (vismVCCI) if vismFarEndAddressType is equal to 'nsap'. In that case, the combination of (vismFarEndNSAPAddress, vismVCCI) will always be unique for any given agent. It thus constitutes a label denoting the scope for a VCCI address space; it has no purpose otherwise. While this object is writeable, it is recommended not to change the value of this object once it has been created. However, upon modification, it will be ensured that the resulting combination of VCCI and far end NSAP address is unique (as long as the far end address type is GWID). Requests that would result in a non-unique combination will be rejected. Beyond this, there are no other integrity constraints that will be enforced for this object. This includes network-level consistency with the actual address of the remote peer. The value of this object cannot be modified when there are active calls on this PVC. When the user adds a connection, by default the value of this object will be set to vismRemoteNSAP, unless the user specifies a value for this object. This object is represented as hex (0 .. 9,A .. F). ")


class _VismVCCI_Type(Integer32):
    """Custom type vismVCCI based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismVCCI_Type.__name__ = "Integer32"
_VismVCCI_Object = MibTableColumn
vismVCCI = _VismVCCI_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 45),
    _VismVCCI_Type()
)
vismVCCI.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismVCCI.setStatus("current")
if mibBuilder.loadTexts:
    vismVCCI.setDescription("The VCCI, or Virtual Circuit Connection Identifier, is a variable that identifies a virtual circuit connection between two nodes. A virtual circuit connection, or VCC, consists of one virtual circuit link or a series of concatenated virtual circuit links. In its most common usage, the value of the VCCI is unique between the nodes at the extremities of the virtual circuit connection, but not on a network-wide basis. Hence, its value needs to be qualified by the ATM addresses of these end nodes. At one of these end nodes, its value needs to be qualified by the ATM address of the far-end node. Some applications can extend this definition to make the VCCI value unique on a network-wide basis. This is specially possible when VCCIs are administered from a management system and not locally assigned by a node. In this MIB, the VCCI serves as a label to be assigned by an external application. VCCIs need to be unique for a given remote peer, however, the same VCCI can be reused for different remote peers. Accordingly, the combination of (remote address, VCCI) will always be unique for any given agent. This allows a controller to refer to a VC by the VCCI and remote peer address, in contrast to VPI/VCI and port. It thus constitutes a convenience feature, providing an alternative identification scheme for a VC which is managed by an outside user, such as a management system. The remote peer address can be specified in NSAP, E.164, or GWID format, as indicated by the address type (vismRemoteAddressType). Depending on the address type specified, uniqueness will be relative to NSAP, E.164 address, or GWID. It is recommended not to change the value of this object once it has been created. However, upon modification, it will be ensured that the resulting combination of VCCI and remote address is unique. Requests that would result in a non-unique combination will be rejected. Beyond this, there are no other integrity constraints that will be enforced for this object. This includes network-level consistency whether the remote peer, or an external controller, use the same VCCI designation for the VC. ")


class _VismConnAdminStatus_Type(Integer32):
    """Custom type vismConnAdminStatus based on Integer32"""
    defaultValue = 1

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


_VismConnAdminStatus_Type.__name__ = "Integer32"
_VismConnAdminStatus_Object = MibTableColumn
vismConnAdminStatus = _VismConnAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 46),
    _VismConnAdminStatus_Type()
)
vismConnAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismConnAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismConnAdminStatus.setDescription("This object specifies channel administration status. 'up (1)' : Indicates the status channel is up. 'down (2)' : Indicates the channel is down or out of service. ")


class _VismChanPrefRouteId_Type(Unsigned32):
    """Custom type vismChanPrefRouteId based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismChanPrefRouteId_Type.__name__ = "Unsigned32"
_VismChanPrefRouteId_Object = MibTableColumn
vismChanPrefRouteId = _VismChanPrefRouteId_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 47),
    _VismChanPrefRouteId_Type()
)
vismChanPrefRouteId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanPrefRouteId.setStatus("current")
if mibBuilder.loadTexts:
    vismChanPrefRouteId.setReference("cwaPrefRouteConfTable from CISCO-WAN-ATM-PREF-ROUTE-MIB")
if mibBuilder.loadTexts:
    vismChanPrefRouteId.setDescription("This object serves to associate a preferred route with a connection. The value of '0' means no preferred route is associated with this connection. Usage: - If the value of this set to 0, the object vismChanDirectRoute is automatically set to FALSE by the agent. - The preferred route is defined in cwaPrefRouteConfTable object.")


class _VismChanDirectRoute_Type(TruthValue):
    """Custom type vismChanDirectRoute based on TruthValue"""
    defaultValue = 2


_VismChanDirectRoute_Type.__name__ = "TruthValue"
_VismChanDirectRoute_Object = MibTableColumn
vismChanDirectRoute = _VismChanDirectRoute_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 48),
    _VismChanDirectRoute_Type()
)
vismChanDirectRoute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanDirectRoute.setStatus("current")
if mibBuilder.loadTexts:
    vismChanDirectRoute.setDescription("This object serves to associate a preferred route as directed route (corresponds to the preferred route object vismChanPrefRouteId). A directed route specifies that the associated preferred route is the only permission route for the connection to take. Should the associated preferred route be unavailable, the connection is failed. The object is not applicable if there is no associated preferred route with the connection or in other words if the object vismChanPrefRouteId has a value of 0.")


class _VismChanAisSuppression_Type(TruthValue):
    """Custom type vismChanAisSuppression based on TruthValue"""
    defaultValue = 2


_VismChanAisSuppression_Type.__name__ = "TruthValue"
_VismChanAisSuppression_Object = MibTableColumn
vismChanAisSuppression = _VismChanAisSuppression_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 49),
    _VismChanAisSuppression_Type()
)
vismChanAisSuppression.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanAisSuppression.setStatus("current")
if mibBuilder.loadTexts:
    vismChanAisSuppression.setDescription("AIS suppression can be enabled(true) or disabled(false). When AIS suppression is disabled on a PVC, ATM network alarms on that PVC will immediately propagate to the TDM side and cause T1/E1 line alarms. When AIS suppression is enabled on a PVC, ATM network alarms will not propagate to the TDM side and cause T1/E1 line alarms for the duration of the AIS delay time setting. However, if the ATM network alarms persist causing the AIS delay timer to expire, the ATM network alarms will be allowed to propagate onto the TDM side and cause T1/E1 line alarms.")


class _VismChanAisDelayTime_Type(Unsigned32):
    """Custom type vismChanAisDelayTime based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_VismChanAisDelayTime_Type.__name__ = "Unsigned32"
_VismChanAisDelayTime_Object = MibTableColumn
vismChanAisDelayTime = _VismChanAisDelayTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 50),
    _VismChanAisDelayTime_Type()
)
vismChanAisDelayTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanAisDelayTime.setStatus("current")
if mibBuilder.loadTexts:
    vismChanAisDelayTime.setDescription("This object defines the duration for which ATM network alarms on this PVC will be prevented from propagating onto the TDM side when AIS suppression is enabled.")


class _VismChanUserMaxPCRBandwidth_Type(Unsigned32):
    """Custom type vismChanUserMaxPCRBandwidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismChanUserMaxPCRBandwidth_Type.__name__ = "Unsigned32"
_VismChanUserMaxPCRBandwidth_Object = MibTableColumn
vismChanUserMaxPCRBandwidth = _VismChanUserMaxPCRBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 51),
    _VismChanUserMaxPCRBandwidth_Type()
)
vismChanUserMaxPCRBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanUserMaxPCRBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    vismChanUserMaxPCRBandwidth.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanUserMaxPCRBandwidth.setDescription("This indicates a user configured bandwidth (Peak Cell Rate) in cells per second from the local end i.e in the ingress direction of the PVC. For a VoIP bearer PVC, the max value is 75600 cps. For a VoIP control PVC, the max value is 24400 cps. For AAL2 PVCs, the PCR to be specified has to be computed based on: a) The no. of channels multiplexed on an AAL2 PVC b) The Codec (Compression Algorithm) used. c) The VAD factor d) Partial fill factor. For a AAL2 bearer PVC, the max value is 60,000 cps on E1 card and 50,000 cps on T1 card. For a signaling PVC, the max value is 400 cps. This parameter can not be changed when there are calls active on the PVC. For a VOIP bearer PVC the max allowed value is 80000. For a VOIP control PVC the max allowed value is 20000. increased as we will allow 248 endpoints. For Aal2 the values remain the same 50000/60000. For vbr connections the minimum value of PCR is 15. ")


class _VismChanUserMaxScrIngress_Type(Unsigned32):
    """Custom type vismChanUserMaxScrIngress based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismChanUserMaxScrIngress_Type.__name__ = "Unsigned32"
_VismChanUserMaxScrIngress_Object = MibTableColumn
vismChanUserMaxScrIngress = _VismChanUserMaxScrIngress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 52),
    _VismChanUserMaxScrIngress_Type()
)
vismChanUserMaxScrIngress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanUserMaxScrIngress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanUserMaxScrIngress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanUserMaxScrIngress.setDescription("This object defines a user configured SCR (Sustained Cell Rate) for the PVC. SCR is used for vbr connection types only. Although, based on the value of SCR, any kind of traffic shaping is not done on the VISM card, this value is useful for setting up the parameters for the end-to-end PVC. This value is expressed in units of cells per second. This object defines the SCR value for the ingress direction of the PVC. For a VOIP bearer PVC the max value is 80000. For a VOIP control PVC the max value is 20000 increased as we will allow 248 endpoints. For Aal2 the values remain the same (50000/60000). If the user provides a value that is greater than vismConnPCR then the SET request will be rejected. For vbr connections the allowed range of values of SCR is from 15 - PCR.")


class _VismChanUserMaxMbsIngress_Type(Unsigned32):
    """Custom type vismChanUserMaxMbsIngress based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_VismChanUserMaxMbsIngress_Type.__name__ = "Unsigned32"
_VismChanUserMaxMbsIngress_Object = MibTableColumn
vismChanUserMaxMbsIngress = _VismChanUserMaxMbsIngress_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 53),
    _VismChanUserMaxMbsIngress_Type()
)
vismChanUserMaxMbsIngress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanUserMaxMbsIngress.setStatus("current")
if mibBuilder.loadTexts:
    vismChanUserMaxMbsIngress.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanUserMaxMbsIngress.setDescription("This object defines the user configured MBS (Maximum Burst Size). This object is meaningful for VBR connections only. This object defines the MBS value for the ingress direction of the PVC. The MBS value cannot be greater than 10 times vismChanScrIngress value.")


class _VismChanUserMinPCRBandwidth_Type(Unsigned32):
    """Custom type vismChanUserMinPCRBandwidth based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_VismChanUserMinPCRBandwidth_Type.__name__ = "Unsigned32"
_VismChanUserMinPCRBandwidth_Object = MibTableColumn
vismChanUserMinPCRBandwidth = _VismChanUserMinPCRBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 54),
    _VismChanUserMinPCRBandwidth_Type()
)
vismChanUserMinPCRBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanUserMinPCRBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    vismChanUserMinPCRBandwidth.setUnits("cells-per-second")
if mibBuilder.loadTexts:
    vismChanUserMinPCRBandwidth.setDescription("This indicates a user configured minimum number of cells that will be required to keep the connection up.")


class _VismChanUserPcrNumber_Type(Integer32):
    """Custom type vismChanUserPcrNumber based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("userConfiguredMaxBandwidth", 1),
          ("userConfiguredMinBandwidth", 2))
    )


_VismChanUserPcrNumber_Type.__name__ = "Integer32"
_VismChanUserPcrNumber_Object = MibTableColumn
vismChanUserPcrNumber = _VismChanUserPcrNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 1, 1, 55),
    _VismChanUserPcrNumber_Type()
)
vismChanUserPcrNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismChanUserPcrNumber.setStatus("current")
if mibBuilder.loadTexts:
    vismChanUserPcrNumber.setDescription("This indicates which bandwidth value the user has chosen. This value cannot be specified when adding the connection. It can be modified once the connection has been added. If it has a value of userConfiguredMaxBandwidth, it indicates that the bandwidth configured at the time of adding the connection will be used. If it takes a value of userConfiguredMinBandwidth then the minimum bandwidth will be applied as the current PCR value. A derived minimum value, from this value, will be applied for SCR and MBS values.")


class _VismChanNumNextAvailable_Type(Integer32):
    """Custom type vismChanNumNextAvailable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 510),
    )


_VismChanNumNextAvailable_Type.__name__ = "Integer32"
_VismChanNumNextAvailable_Object = MibScalar
vismChanNumNextAvailable = _VismChanNumNextAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 1, 2),
    _VismChanNumNextAvailable_Type()
)
vismChanNumNextAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanNumNextAvailable.setStatus("current")
if mibBuilder.loadTexts:
    vismChanNumNextAvailable.setDescription("This object contains the next unused channel number. When channels are available the range is 32..510. This number can be used in channel config table. Value 0 for this object indicates that no more channels are available.")
_VismChanStateGrp_ObjectIdentity = ObjectIdentity
vismChanStateGrp = _VismChanStateGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2)
)
_VismChanStateGrpTable_Object = MibTable
vismChanStateGrpTable = _VismChanStateGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1)
)
if mibBuilder.loadTexts:
    vismChanStateGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismChanStateGrpTable.setDescription("voice connection state table.")
_VismChanStateGrpEntry_Object = MibTableRow
vismChanStateGrpEntry = _VismChanStateGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1, 1)
)
vismChanStateGrpEntry.setIndexNames(
    (0, "CISCO-VISM-CONN-MIB", "vismStateChanNum"),
)
if mibBuilder.loadTexts:
    vismChanStateGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismChanStateGrpEntry.setDescription("An entry for each channel (PVC).")


class _VismStateChanNum_Type(Integer32):
    """Custom type vismStateChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(131, 510),
    )


_VismStateChanNum_Type.__name__ = "Integer32"
_VismStateChanNum_Object = MibTableColumn
vismStateChanNum = _VismStateChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1, 1, 1),
    _VismStateChanNum_Type()
)
vismStateChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismStateChanNum.setStatus("current")
if mibBuilder.loadTexts:
    vismStateChanNum.setDescription("Refers to the channel Number LCN. ")


class _VismChanState_Type(Integer32):
    """Custom type vismChanState based on Integer32"""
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
          ("okay", 2),
          ("alarm", 3))
    )


_VismChanState_Type.__name__ = "Integer32"
_VismChanState_Object = MibTableColumn
vismChanState = _VismChanState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1, 1, 2),
    _VismChanState_Type()
)
vismChanState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanState.setDescription("This object indicates the channel status. 'notConfigured (1)' : Indicates the channel is not configured. 'okay (2)' : Indicates the channel is healthy, i.e not experiencing error condition. 'alarm (3)' : Indicates the channel is in alarm state. ")


class _VismChanXmtATMState_Type(Integer32):
    """Custom type vismChanXmtATMState based on Integer32"""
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
          ("sendingAIS", 3),
          ("sendingFERF", 4))
    )


_VismChanXmtATMState_Type.__name__ = "Integer32"
_VismChanXmtATMState_Object = MibTableColumn
vismChanXmtATMState = _VismChanXmtATMState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1, 1, 3),
    _VismChanXmtATMState_Type()
)
vismChanXmtATMState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanXmtATMState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanXmtATMState.setDescription("This object indicates the transmit state of channel on the ATM side(towards the network). 'other (1)' : Indicates the transmit channel is in unknown state. 'normal (2)' : Indicates the transmit channel is in a normal state. 'sendingAIS (3)' : Indicates the transmit channel is sending AIS alarm toward the network side. 'sendingFERF (4)' : Indicates the transmit channel is sending Far End Receive Failure alarm cells to the network side. ")


class _VismChanRcvATMState_Type(Integer32):
    """Custom type vismChanRcvATMState based on Integer32"""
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
          ("receivingAIS", 3),
          ("receivingFERF", 4),
          ("oamFailure", 5))
    )


_VismChanRcvATMState_Type.__name__ = "Integer32"
_VismChanRcvATMState_Object = MibTableColumn
vismChanRcvATMState = _VismChanRcvATMState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1, 1, 4),
    _VismChanRcvATMState_Type()
)
vismChanRcvATMState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanRcvATMState.setStatus("current")
if mibBuilder.loadTexts:
    vismChanRcvATMState.setDescription("This object indicates the receive state of channel on the ATM side(from the network). 'other (1)' : Indicates the receive channel is in unknown state. 'normal (2)' : Indicates the receive channel is in a normal state. 'receivingAIS (3)' : Indicates the receive channel is receiving AIS alarm cells from the network side. 'receivingFERF (4)' : Indicates the receive channel is receiving Far End Receive Failure alarm cells from the network side. 'oamFailure (5)' : Indicates that the receive channel has failed OAM end-to-end loopback. ")


class _VismChanStatusBitMap_Type(Integer32):
    """Custom type vismChanStatusBitMap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismChanStatusBitMap_Type.__name__ = "Integer32"
_VismChanStatusBitMap_Object = MibTableColumn
vismChanStatusBitMap = _VismChanStatusBitMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 3, 2, 1, 1, 5),
    _VismChanStatusBitMap_Type()
)
vismChanStatusBitMap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismChanStatusBitMap.setStatus("current")
if mibBuilder.loadTexts:
    vismChanStatusBitMap.setDescription("This object indicates the consolidated bit map of the channel alarm state. Individual bit positions are as defined below, all reserved bits will be set to zero. Bit position Fail/Alarm Reason ------------ ---------- ------ 0 Alarm Reserved 1 Alarm n/w side CC failure/AIS/RDI Rx 2 Fail Conditioned (Abit from n/w) 3 Alarm Reserved 4 Fail Reserved 5 Fail Reserved 6 Alarm Reserved 7 Alarm Reserved Fail bitmap mask : 0x34 Alarm bitmap mask: 0xCB ")
_CiscoVismConnMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismConnMIBConformance = _CiscoVismConnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2)
)
_CiscoVismConnMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismConnMIBGroups = _CiscoVismConnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 1)
)
_CiscoVismConnMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismConnMIBCompliances = _CiscoVismConnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 2)
)

# Managed Objects groups

ciscoVismConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 1, 1)
)
ciscoVismConnGroup.setObjects(
      *(("CISCO-VISM-CONN-MIB", "vismChanNumNextAvailable"),
        ("CISCO-VISM-CONN-MIB", "vismCnfChanNum"),
        ("CISCO-VISM-CONN-MIB", "vismChanRowStatus"),
        ("CISCO-VISM-CONN-MIB", "vismChanPortNum"),
        ("CISCO-VISM-CONN-MIB", "vismChanLocRmtLpbkState"),
        ("CISCO-VISM-CONN-MIB", "vismChanTestType"),
        ("CISCO-VISM-CONN-MIB", "vismChanTestState"),
        ("CISCO-VISM-CONN-MIB", "vismChanRTDResult"),
        ("CISCO-VISM-CONN-MIB", "vismChanPvcType"),
        ("CISCO-VISM-CONN-MIB", "vismChanConnType"),
        ("CISCO-VISM-CONN-MIB", "vismLocalVpi"),
        ("CISCO-VISM-CONN-MIB", "vismLocalVci"),
        ("CISCO-VISM-CONN-MIB", "vismLocalNSAP"),
        ("CISCO-VISM-CONN-MIB", "vismRemoteVpi"),
        ("CISCO-VISM-CONN-MIB", "vismRemoteVci"),
        ("CISCO-VISM-CONN-MIB", "vismRemoteNSAP"),
        ("CISCO-VISM-CONN-MIB", "vismMastership"),
        ("CISCO-VISM-CONN-MIB", "vismVpcFlag"),
        ("CISCO-VISM-CONN-MIB", "vismConnServiceType"),
        ("CISCO-VISM-CONN-MIB", "vismRoutingPriority"),
        ("CISCO-VISM-CONN-MIB", "vismMaxCost"),
        ("CISCO-VISM-CONN-MIB", "vismRestrictTrunkType"),
        ("CISCO-VISM-CONN-MIB", "vismConnPCR"),
        ("CISCO-VISM-CONN-MIB", "vismConnPercentUtil"),
        ("CISCO-VISM-CONN-MIB", "vismConnRemotePCR"),
        ("CISCO-VISM-CONN-MIB", "vismConnRemotePercentUtil"),
        ("CISCO-VISM-CONN-MIB", "vismChanProtection"),
        ("CISCO-VISM-CONN-MIB", "vismChanPreference"),
        ("CISCO-VISM-CONN-MIB", "vismChanActivityState"),
        ("CISCO-VISM-CONN-MIB", "vismChanLockingState"),
        ("CISCO-VISM-CONN-MIB", "vismChanScrIngress"),
        ("CISCO-VISM-CONN-MIB", "vismChanMbsIngress"),
        ("CISCO-VISM-CONN-MIB", "vismChanCdvt"),
        ("CISCO-VISM-CONN-MIB", "vismChanClrIngress"),
        ("CISCO-VISM-CONN-MIB", "vismConnPCREgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanScrEgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanMbsEgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanClrEgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanApplication"),
        ("CISCO-VISM-CONN-MIB", "vismChanFallbackLcn"),
        ("CISCO-VISM-CONN-MIB", "vismChanReroute"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndAddressType"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndE164Address"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndGWIDAddress"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndNSAPAddress"),
        ("CISCO-VISM-CONN-MIB", "vismVCCI"),
        ("CISCO-VISM-CONN-MIB", "vismConnAdminStatus"))
)
if mibBuilder.loadTexts:
    ciscoVismConnGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVismConnGroup.setDescription("A collection of objects providing information applicable to connections in VISM Module. ")

ciscoVismConnStateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 1, 2)
)
ciscoVismConnStateGroup.setObjects(
      *(("CISCO-VISM-CONN-MIB", "vismStateChanNum"),
        ("CISCO-VISM-CONN-MIB", "vismChanState"),
        ("CISCO-VISM-CONN-MIB", "vismChanXmtATMState"),
        ("CISCO-VISM-CONN-MIB", "vismChanRcvATMState"),
        ("CISCO-VISM-CONN-MIB", "vismChanStatusBitMap"))
)
if mibBuilder.loadTexts:
    ciscoVismConnStateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismConnStateGroup.setDescription("A collection of objects related to state of VISM connections. ")

ciscoVismConnGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 1, 3)
)
ciscoVismConnGroupRev1.setObjects(
      *(("CISCO-VISM-CONN-MIB", "vismChanNumNextAvailable"),
        ("CISCO-VISM-CONN-MIB", "vismCnfChanNum"),
        ("CISCO-VISM-CONN-MIB", "vismChanRowStatus"),
        ("CISCO-VISM-CONN-MIB", "vismChanPortNum"),
        ("CISCO-VISM-CONN-MIB", "vismChanLocRmtLpbkState"),
        ("CISCO-VISM-CONN-MIB", "vismChanTestType"),
        ("CISCO-VISM-CONN-MIB", "vismChanTestState"),
        ("CISCO-VISM-CONN-MIB", "vismChanRTDResult"),
        ("CISCO-VISM-CONN-MIB", "vismChanPvcType"),
        ("CISCO-VISM-CONN-MIB", "vismChanConnType"),
        ("CISCO-VISM-CONN-MIB", "vismLocalVpi"),
        ("CISCO-VISM-CONN-MIB", "vismLocalVci"),
        ("CISCO-VISM-CONN-MIB", "vismLocalNSAP"),
        ("CISCO-VISM-CONN-MIB", "vismRemoteVpi"),
        ("CISCO-VISM-CONN-MIB", "vismRemoteVci"),
        ("CISCO-VISM-CONN-MIB", "vismRemoteNSAP"),
        ("CISCO-VISM-CONN-MIB", "vismMastership"),
        ("CISCO-VISM-CONN-MIB", "vismVpcFlag"),
        ("CISCO-VISM-CONN-MIB", "vismConnServiceType"),
        ("CISCO-VISM-CONN-MIB", "vismRoutingPriority"),
        ("CISCO-VISM-CONN-MIB", "vismMaxCost"),
        ("CISCO-VISM-CONN-MIB", "vismRestrictTrunkType"),
        ("CISCO-VISM-CONN-MIB", "vismConnPCR"),
        ("CISCO-VISM-CONN-MIB", "vismConnPercentUtil"),
        ("CISCO-VISM-CONN-MIB", "vismConnRemotePCR"),
        ("CISCO-VISM-CONN-MIB", "vismConnRemotePercentUtil"),
        ("CISCO-VISM-CONN-MIB", "vismChanProtection"),
        ("CISCO-VISM-CONN-MIB", "vismChanPreference"),
        ("CISCO-VISM-CONN-MIB", "vismChanActivityState"),
        ("CISCO-VISM-CONN-MIB", "vismChanLockingState"),
        ("CISCO-VISM-CONN-MIB", "vismChanScrIngress"),
        ("CISCO-VISM-CONN-MIB", "vismChanMbsIngress"),
        ("CISCO-VISM-CONN-MIB", "vismChanCdvt"),
        ("CISCO-VISM-CONN-MIB", "vismChanClrIngress"),
        ("CISCO-VISM-CONN-MIB", "vismConnPCREgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanScrEgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanMbsEgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanClrEgress"),
        ("CISCO-VISM-CONN-MIB", "vismChanApplication"),
        ("CISCO-VISM-CONN-MIB", "vismChanFallbackLcn"),
        ("CISCO-VISM-CONN-MIB", "vismChanReroute"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndAddressType"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndE164Address"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndGWIDAddress"),
        ("CISCO-VISM-CONN-MIB", "vismFarEndNSAPAddress"),
        ("CISCO-VISM-CONN-MIB", "vismVCCI"),
        ("CISCO-VISM-CONN-MIB", "vismConnAdminStatus"),
        ("CISCO-VISM-CONN-MIB", "vismChanPrefRouteId"),
        ("CISCO-VISM-CONN-MIB", "vismChanDirectRoute"),
        ("CISCO-VISM-CONN-MIB", "vismChanAisSuppression"),
        ("CISCO-VISM-CONN-MIB", "vismChanAisDelayTime"),
        ("CISCO-VISM-CONN-MIB", "vismChanUserMaxPCRBandwidth"),
        ("CISCO-VISM-CONN-MIB", "vismChanUserMaxScrIngress"),
        ("CISCO-VISM-CONN-MIB", "vismChanUserMaxMbsIngress"),
        ("CISCO-VISM-CONN-MIB", "vismChanUserMinPCRBandwidth"),
        ("CISCO-VISM-CONN-MIB", "vismChanUserPcrNumber"))
)
if mibBuilder.loadTexts:
    ciscoVismConnGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismConnGroupRev1.setDescription("A collection of objects providing information applicable to connections in VISM Module.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismConnCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 2, 1)
)
ciscoVismConnCompliance.setObjects(
      *(("CISCO-VISM-CONN-MIB", "ciscoVismConnGroup"),
        ("CISCO-VISM-CONN-MIB", "ciscoVismConnStateGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismConnCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVismConnCompliance.setDescription("The compliance statement for SNMP entities which support Connections in VISM Module. ")

ciscoVismConnComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 86, 2, 2, 2)
)
ciscoVismConnComplianceRev1.setObjects(
      *(("CISCO-VISM-CONN-MIB", "ciscoVismConnGroupRev1"),
        ("CISCO-VISM-CONN-MIB", "ciscoVismConnStateGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismConnComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismConnComplianceRev1.setDescription("The compliance statement for SNMP entities which support Connections in VISM Module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-CONN-MIB",
    **{"vismChanCnfGrpTable": vismChanCnfGrpTable,
       "vismChanCnfGrpEntry": vismChanCnfGrpEntry,
       "vismCnfChanNum": vismCnfChanNum,
       "vismChanRowStatus": vismChanRowStatus,
       "vismChanPortNum": vismChanPortNum,
       "vismChanLocRmtLpbkState": vismChanLocRmtLpbkState,
       "vismChanTestType": vismChanTestType,
       "vismChanTestState": vismChanTestState,
       "vismChanRTDResult": vismChanRTDResult,
       "vismChanPvcType": vismChanPvcType,
       "vismChanConnType": vismChanConnType,
       "vismLocalVpi": vismLocalVpi,
       "vismLocalVci": vismLocalVci,
       "vismLocalNSAP": vismLocalNSAP,
       "vismRemoteVpi": vismRemoteVpi,
       "vismRemoteVci": vismRemoteVci,
       "vismRemoteNSAP": vismRemoteNSAP,
       "vismMastership": vismMastership,
       "vismVpcFlag": vismVpcFlag,
       "vismConnServiceType": vismConnServiceType,
       "vismRoutingPriority": vismRoutingPriority,
       "vismMaxCost": vismMaxCost,
       "vismRestrictTrunkType": vismRestrictTrunkType,
       "vismConnPCR": vismConnPCR,
       "vismConnPercentUtil": vismConnPercentUtil,
       "vismConnRemotePCR": vismConnRemotePCR,
       "vismConnRemotePercentUtil": vismConnRemotePercentUtil,
       "vismChanProtection": vismChanProtection,
       "vismChanPreference": vismChanPreference,
       "vismChanActivityState": vismChanActivityState,
       "vismChanLockingState": vismChanLockingState,
       "vismChanScrIngress": vismChanScrIngress,
       "vismChanMbsIngress": vismChanMbsIngress,
       "vismChanClrIngress": vismChanClrIngress,
       "vismChanCdvt": vismChanCdvt,
       "vismConnPCREgress": vismConnPCREgress,
       "vismChanScrEgress": vismChanScrEgress,
       "vismChanMbsEgress": vismChanMbsEgress,
       "vismChanClrEgress": vismChanClrEgress,
       "vismChanApplication": vismChanApplication,
       "vismChanFallbackLcn": vismChanFallbackLcn,
       "vismChanReroute": vismChanReroute,
       "vismFarEndAddressType": vismFarEndAddressType,
       "vismFarEndE164Address": vismFarEndE164Address,
       "vismFarEndGWIDAddress": vismFarEndGWIDAddress,
       "vismFarEndNSAPAddress": vismFarEndNSAPAddress,
       "vismVCCI": vismVCCI,
       "vismConnAdminStatus": vismConnAdminStatus,
       "vismChanPrefRouteId": vismChanPrefRouteId,
       "vismChanDirectRoute": vismChanDirectRoute,
       "vismChanAisSuppression": vismChanAisSuppression,
       "vismChanAisDelayTime": vismChanAisDelayTime,
       "vismChanUserMaxPCRBandwidth": vismChanUserMaxPCRBandwidth,
       "vismChanUserMaxScrIngress": vismChanUserMaxScrIngress,
       "vismChanUserMaxMbsIngress": vismChanUserMaxMbsIngress,
       "vismChanUserMinPCRBandwidth": vismChanUserMinPCRBandwidth,
       "vismChanUserPcrNumber": vismChanUserPcrNumber,
       "vismChanNumNextAvailable": vismChanNumNextAvailable,
       "vismChanStateGrp": vismChanStateGrp,
       "vismChanStateGrpTable": vismChanStateGrpTable,
       "vismChanStateGrpEntry": vismChanStateGrpEntry,
       "vismStateChanNum": vismStateChanNum,
       "vismChanState": vismChanState,
       "vismChanXmtATMState": vismChanXmtATMState,
       "vismChanRcvATMState": vismChanRcvATMState,
       "vismChanStatusBitMap": vismChanStatusBitMap,
       "ciscoVismConnMIB": ciscoVismConnMIB,
       "ciscoVismConnMIBConformance": ciscoVismConnMIBConformance,
       "ciscoVismConnMIBGroups": ciscoVismConnMIBGroups,
       "ciscoVismConnGroup": ciscoVismConnGroup,
       "ciscoVismConnStateGroup": ciscoVismConnStateGroup,
       "ciscoVismConnGroupRev1": ciscoVismConnGroupRev1,
       "ciscoVismConnMIBCompliances": ciscoVismConnMIBCompliances,
       "ciscoVismConnCompliance": ciscoVismConnCompliance,
       "ciscoVismConnComplianceRev1": ciscoVismConnComplianceRev1}
)

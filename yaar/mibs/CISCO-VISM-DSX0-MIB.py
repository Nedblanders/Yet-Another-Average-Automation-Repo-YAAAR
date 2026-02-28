# SNMP MIB module (CISCO-VISM-DSX0-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-DSX0-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:12:17 2026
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

(cardSpecific,
 dsx0Vism) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "cardSpecific",
    "dsx0Vism")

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

ciscoVismDsx0MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 81)
)
if mibBuilder.loadTexts:
    ciscoVismDsx0MIB.setRevisions(
        ("2004-03-11 00:00",
         "2003-08-03 00:00",
         "2003-06-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismDsx0MIB.setLastUpdated("200403110000Z")
if mibBuilder.loadTexts:
    ciscoVismDsx0MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismDsx0MIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismDsx0MIB.setDescription("This MIB module contains ds0 configuration, Status and DS0 related information on a DS1 interface supported in VISM module. VISM is a Voice Interworking Service Module supported in MGX8250 and MGX8850 and other MGX products. Terminologies used: line : Same as the Physical Interface. DS1 line signifies DS1 interface.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismDs0CardStats_ObjectIdentity = ObjectIdentity
vismDs0CardStats = _VismDs0CardStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24)
)


class _VismTotalDs0Count_Type(Integer32):
    """Custom type vismTotalDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismTotalDs0Count_Type.__name__ = "Integer32"
_VismTotalDs0Count_Object = MibScalar
vismTotalDs0Count = _VismTotalDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24, 1),
    _VismTotalDs0Count_Type()
)
vismTotalDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismTotalDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    vismTotalDs0Count.setDescription("This is the total number of ds0s configured the card.")


class _VismFreeDs0Count_Type(Integer32):
    """Custom type vismFreeDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismFreeDs0Count_Type.__name__ = "Integer32"
_VismFreeDs0Count_Object = MibScalar
vismFreeDs0Count = _VismFreeDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24, 2),
    _VismFreeDs0Count_Type()
)
vismFreeDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismFreeDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    vismFreeDs0Count.setDescription("This is the number of free ds0s on the card.")


class _VismActiveDs0Count_Type(Integer32):
    """Custom type vismActiveDs0Count based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismActiveDs0Count_Type.__name__ = "Integer32"
_VismActiveDs0Count_Object = MibScalar
vismActiveDs0Count = _VismActiveDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24, 3),
    _VismActiveDs0Count_Type()
)
vismActiveDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismActiveDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    vismActiveDs0Count.setDescription("This is the number of active ds0s on the card.")


class _VismBlockDs0Count_Type(Integer32):
    """Custom type vismBlockDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismBlockDs0Count_Type.__name__ = "Integer32"
_VismBlockDs0Count_Object = MibScalar
vismBlockDs0Count = _VismBlockDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24, 4),
    _VismBlockDs0Count_Type()
)
vismBlockDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismBlockDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    vismBlockDs0Count.setDescription("This is the number of blocked ds0s on the card.")


class _VismActiveHighWaterMark_Type(Integer32):
    """Custom type vismActiveHighWaterMark based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismActiveHighWaterMark_Type.__name__ = "Integer32"
_VismActiveHighWaterMark_Object = MibScalar
vismActiveHighWaterMark = _VismActiveHighWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24, 5),
    _VismActiveHighWaterMark_Type()
)
vismActiveHighWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismActiveHighWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    vismActiveHighWaterMark.setDescription("This is the high water mark number of ds0s that were active simultaneously on the card.")


class _VismDs0CardStatsClrButton_Type(Integer32):
    """Custom type vismDs0CardStatsClrButton based on Integer32"""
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


_VismDs0CardStatsClrButton_Type.__name__ = "Integer32"
_VismDs0CardStatsClrButton_Object = MibScalar
vismDs0CardStatsClrButton = _VismDs0CardStatsClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 3, 24, 6),
    _VismDs0CardStatsClrButton_Type()
)
vismDs0CardStatsClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismDs0CardStatsClrButton.setStatus("current")
if mibBuilder.loadTexts:
    vismDs0CardStatsClrButton.setDescription("This variable is used to clear all the vism Ds0 card stats. 1 = No action, 2 = Clear alarm")
_Dsx0VismCnfTable_Object = MibTable
dsx0VismCnfTable = _Dsx0VismCnfTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1)
)
if mibBuilder.loadTexts:
    dsx0VismCnfTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx0VismCnfTable.setDescription("The entries in this table are created and deleted implicitly at the time of adding and deleting the line. For every DS0 on a line, one row will be created.")
_Dsx0VismCnfEntry_Object = MibTableRow
dsx0VismCnfEntry = _Dsx0VismCnfEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1)
)
dsx0VismCnfEntry.setIndexNames(
    (0, "CISCO-VISM-DSX0-MIB", "ds0IfIndex"),
)
if mibBuilder.loadTexts:
    dsx0VismCnfEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx0VismCnfEntry.setDescription("This ds0 table contains both cas related and non cas related parameters. The non cas related parameters are applicable accross all line signaling types, while the following cas related parameters are applicable only if the signaling type of the line(DS1/E1 Interface) to which this ds0 belongs is cas. ds0IdleCode ds0SeizedCode ds0ReceivedCode ds0CasVariantName ds0CasCadenceOnTime ds0CasCadenceOffTime ds0InsertLocalCas ds0LocalCasPattern ds0CasParameterSource ds0CasOnHookMinMakeTime ds0CasOffHookMinMakeTime ds0CasWinkMinMakeTime ds0CasWinkMaxMakeTime ds0CasWinkBreakTime ds0CasGlareTime ds0CasGaurdTime ds0CasDelayImmedStart ds0CasMinDelayDialTime ds0CasMinStartDialTime ds0CasFlashMinMakeTime ds0CasFlashMaxMakeTime ds0CasDirectionality ds0CasGlarePolicy ds0CasIncomingMgcpPackage ds0CasOutgoingMgcpPackage When the line signaling type changes from cas to non-cas and vice versa, then the user will be forced to delete endpoint/ccs channels associated with any ds0 on that line When an endpoint is deleted the ds0CasVariantName associated with that endpoint will also be implicitly deleted. Other than that none of the above cas related parameters are modified across line signaling type changes.")


class _Ds0IfIndex_Type(Integer32):
    """Custom type ds0IfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 248),
    )


_Ds0IfIndex_Type.__name__ = "Integer32"
_Ds0IfIndex_Object = MibTableColumn
ds0IfIndex = _Ds0IfIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 1),
    _Ds0IfIndex_Type()
)
ds0IfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0IfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ds0IfIndex.setDescription("This attribute defines the index for this table. This is derived from the following formula: index = 31 * (Ds1# - 1) + ds0# where : Ds1# - The T1/E1 line number in the range 1 - 8. ds0# - The ds0 channel number ranging from 1 to 24 for T1 and 1 to 31 for E1.")
_Ds0RobbedBitSignalling_Type = TruthValue
_Ds0RobbedBitSignalling_Object = MibTableColumn
ds0RobbedBitSignalling = _Ds0RobbedBitSignalling_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 2),
    _Ds0RobbedBitSignalling_Type()
)
ds0RobbedBitSignalling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0RobbedBitSignalling.setStatus("current")
if mibBuilder.loadTexts:
    ds0RobbedBitSignalling.setDescription("This object indicates if Robbed Bit Signalling is turned on or off for a given ds0. This only applies to DS0s on a DS1 link. For E1 links the value is always off (false). For T1 links, the default value is true if the line is configured for CAS signaling, the default value is false if the line is configured for CCS signaling or no signaling.")


class _Ds0IdleCode_Type(Integer32):
    """Custom type ds0IdleCode based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_Ds0IdleCode_Type.__name__ = "Integer32"
_Ds0IdleCode_Object = MibTableColumn
ds0IdleCode = _Ds0IdleCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 3),
    _Ds0IdleCode_Type()
)
ds0IdleCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0IdleCode.setStatus("current")
if mibBuilder.loadTexts:
    ds0IdleCode.setDescription("This object contains the code transmitted in the ABCD bits when the ds0 is not connected and ds0TransmitCodesEnable is enabled. The object is a bitmap and the various bit positions are: Bit 0 (value 1) D bit Bit 1 (value 2) C bit Bit 2 (value 4) B bit Bit 3 (value 8) A bit This object is useful for ds0 conditioning to be done if an alarm condition is detected from the network side. DS0 conditioning is implemented in the trunking application only. This object is not applicable in the CAS backhaul application. From vism 2.0.3 release onwards this object can be configured in any mode, but will be applicable only in trunking application and will be ignored in other applications.")


class _Ds0SeizedCode_Type(Integer32):
    """Custom type ds0SeizedCode based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_Ds0SeizedCode_Type.__name__ = "Integer32"
_Ds0SeizedCode_Object = MibTableColumn
ds0SeizedCode = _Ds0SeizedCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 4),
    _Ds0SeizedCode_Type()
)
ds0SeizedCode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0SeizedCode.setStatus("current")
if mibBuilder.loadTexts:
    ds0SeizedCode.setDescription("This object contains the code transmitted in the ABCD bits when the ds0 is connected and ds0TransmitCodesEnable is enabled. The object is a bitmap and the various bit positions are: Bit 0 (value 1) D bit Bit 1 (value 2) C bit Bit 2 (value 4) B bit Bit 3 (value 8) A bit This object is useful for ds0 conditioning to be done if an alarm condition is detected from the network side. DS0 conditioning is implemented in the trunking application only. This object is not applicable in the CAS backhaul application. From vism 2.0.3 release onwards this object can be configured in any mode, but will be applicable only in trunking application and will be ignored in other applications.")


class _Ds0ReceivedCode_Type(Integer32):
    """Custom type ds0ReceivedCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_Ds0ReceivedCode_Type.__name__ = "Integer32"
_Ds0ReceivedCode_Object = MibTableColumn
ds0ReceivedCode = _Ds0ReceivedCode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 5),
    _Ds0ReceivedCode_Type()
)
ds0ReceivedCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0ReceivedCode.setStatus("current")
if mibBuilder.loadTexts:
    ds0ReceivedCode.setDescription("This object contains the code being received in the ABCD bits. The object is a bitmap and the various bit positions are: Bit 0 (value 1) D bit Bit 1 (value 2) C bit Bit 2 (value 4) B bit Bit 3 (value 8) A bit")


class _Ds0TransmitCodesEnable_Type(TruthValue):
    """Custom type ds0TransmitCodesEnable based on TruthValue"""
    defaultValue = 1


_Ds0TransmitCodesEnable_Type.__name__ = "TruthValue"
_Ds0TransmitCodesEnable_Object = MibTableColumn
ds0TransmitCodesEnable = _Ds0TransmitCodesEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 6),
    _Ds0TransmitCodesEnable_Type()
)
ds0TransmitCodesEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0TransmitCodesEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ds0TransmitCodesEnable.setDescription("This object determines if the idle and seized codes are transmitted. If the value of this object is true then the codes are transmitted. This object is not applicable in the CAS backhaul application.")


class _Ds0BundleMapped_Type(Integer32):
    """Custom type ds0BundleMapped based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_Ds0BundleMapped_Type.__name__ = "Integer32"
_Ds0BundleMapped_Object = MibTableColumn
ds0BundleMapped = _Ds0BundleMapped_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 7),
    _Ds0BundleMapped_Type()
)
ds0BundleMapped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0BundleMapped.setStatus("current")
if mibBuilder.loadTexts:
    ds0BundleMapped.setDescription("This object indicates endpoint number as specified by mgEndpointNumber of endpoint table. If it is not associated with any endpoint, then it is set to -1. It should be noted that the endpoint is associated with bearer DS0s only. For signaling channel or DS0 as in the case of CCS channel, there is no endpoint number associated with it and the value is set to -1.")


class _Ds0IfType_Type(Integer32):
    """Custom type ds0IfType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              63,
              81)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("ccs-signaling", 63),
          ("bearer", 81))
    )


_Ds0IfType_Type.__name__ = "Integer32"
_Ds0IfType_Object = MibTableColumn
ds0IfType = _Ds0IfType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 8),
    _Ds0IfType_Type()
)
ds0IfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0IfType.setStatus("current")
if mibBuilder.loadTexts:
    ds0IfType.setDescription("This object indicates the interface type associated with the ds0. bearer(81) : ds0 ifType is considered as bearer if the DS0 is used for carrying voice traffic. ccs-signaling(63): ds0 ifType is considered as ccs-signaling, if the DS0 is configured as the D-channel.")


class _Ds0CasVariantName_Type(DisplayString):
    """Custom type ds0CasVariantName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_Ds0CasVariantName_Type.__name__ = "DisplayString"
_Ds0CasVariantName_Object = MibTableColumn
ds0CasVariantName = _Ds0CasVariantName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 9),
    _Ds0CasVariantName_Type()
)
ds0CasVariantName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasVariantName.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasVariantName.setDescription("This object indicates the index to the CAS variant table. This parameter can be configured after configuring this ds0 as an endpoint. This object cannot be modified while connections exist on this endpoint. The CAS variant table is used for configuring the system parameters associated with various types of CAS signaling methods supported.")


class _Ds0CasCadenceOnTime_Type(Integer32):
    """Custom type ds0CasCadenceOnTime based on Integer32"""
    defaultValue = 75

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 9999),
    )


_Ds0CasCadenceOnTime_Type.__name__ = "Integer32"
_Ds0CasCadenceOnTime_Object = MibTableColumn
ds0CasCadenceOnTime = _Ds0CasCadenceOnTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 10),
    _Ds0CasCadenceOnTime_Type()
)
ds0CasCadenceOnTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasCadenceOnTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasCadenceOnTime.setDescription("This attribute describes the duration during which the digit tone is generated. This object is applicable only for CAS backhaul applications. For trunking application it is not applicable. The value is expresssed in units of milliseconds. From vism2.0.3 release onwards this object can configured in any application, but will be applicable only in non-trunking applications and will be ignored in other applications.")


class _Ds0CasCadenceOffTime_Type(Integer32):
    """Custom type ds0CasCadenceOffTime based on Integer32"""
    defaultValue = 75

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 9999),
    )


_Ds0CasCadenceOffTime_Type.__name__ = "Integer32"
_Ds0CasCadenceOffTime_Object = MibTableColumn
ds0CasCadenceOffTime = _Ds0CasCadenceOffTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 11),
    _Ds0CasCadenceOffTime_Type()
)
ds0CasCadenceOffTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasCadenceOffTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasCadenceOffTime.setDescription("This attribute corresponds to the silence between the digit tones. This object is applicable only for CAS backhaul applications. For trunking application it is not applicable. The value is expresssed in units of milliseconds. From vism2.0.3 release onwards this object can configured in any application, but will be applicable only in non-trunking applications and will be ignored in other applications.")


class _Ds0InsertLocalCas_Type(TruthValue):
    """Custom type ds0InsertLocalCas based on TruthValue"""
    defaultValue = 2


_Ds0InsertLocalCas_Type.__name__ = "TruthValue"
_Ds0InsertLocalCas_Object = MibTableColumn
ds0InsertLocalCas = _Ds0InsertLocalCas_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 12),
    _Ds0InsertLocalCas_Type()
)
ds0InsertLocalCas.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0InsertLocalCas.setStatus("current")
if mibBuilder.loadTexts:
    ds0InsertLocalCas.setDescription("This object tells the framer whether to force the cas bits to a value defined by ds0LocalCasPattern or not. If this is enabled the framer will force the cas (ABCD) bits to a value defined in ds0LocalCasPattern by ignorning the cas bits sent by DSP. Else the framer will transmit the cas bits sent by DSP. Setting of this object is not allowed when the signaling type of this line is cas. Also setting of this object is not allowed when the ds0LoopbackCommand is set to RemoteLoop, because in this situation we are suppose to loopback whatever comes from the TDM side and not force the cas bits to something else. This object can be set only if the line type is T1.")


class _Ds0LocalCasPattern_Type(Integer32):
    """Custom type ds0LocalCasPattern based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_Ds0LocalCasPattern_Type.__name__ = "Integer32"
_Ds0LocalCasPattern_Object = MibTableColumn
ds0LocalCasPattern = _Ds0LocalCasPattern_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 13),
    _Ds0LocalCasPattern_Type()
)
ds0LocalCasPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0LocalCasPattern.setStatus("current")
if mibBuilder.loadTexts:
    ds0LocalCasPattern.setDescription("This object contains the pattern that the cas (ABCD) bits will have when ds0InsertLocalCas is enabled.")


class _Ds0LoopbackCommand_Type(Integer32):
    """Custom type ds0LoopbackCommand based on Integer32"""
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
        *(("noLoop", 1),
          ("remoteLoop", 2),
          ("localLoop", 3))
    )


_Ds0LoopbackCommand_Type.__name__ = "Integer32"
_Ds0LoopbackCommand_Object = MibTableColumn
ds0LoopbackCommand = _Ds0LoopbackCommand_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 14),
    _Ds0LoopbackCommand_Type()
)
ds0LoopbackCommand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0LoopbackCommand.setStatus("current")
if mibBuilder.loadTexts:
    ds0LoopbackCommand.setDescription("This object represents the loopback type at the ds0 level.The ds0 configuration overrides the line level configuration. NoLoop There is no loopback on this ds0. LocalLoop The data received from the ATM side is loopedback to the ATM side. RemoteLoop The data from the TDM side is looped back to the TDM side. Setting of this object to RemoteLoop will not be allowed when insert local cas for this ds0 (ds0InsertLocalCas object) is enabled as we are suppose to force the cas bits to the pattern configured in ds0LocalCasPattern, and not do loopback on the TDM side.")


class _Ds0CasParameterSource_Type(Integer32):
    """Custom type ds0CasParameterSource based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("casAppl", 1),
          ("mibValue", 2))
    )


_Ds0CasParameterSource_Type.__name__ = "Integer32"
_Ds0CasParameterSource_Object = MibTableColumn
ds0CasParameterSource = _Ds0CasParameterSource_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 15),
    _Ds0CasParameterSource_Type()
)
ds0CasParameterSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasParameterSource.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasParameterSource.setDescription("This object indicates VISM whether to read the cas related timer parameters from the casAppl file downloaded for that endpoint or to read from this mib. This gives the flexibility of configuring different cas related timer values for different endpoints associated with the same cas variant. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint.")


class _Ds0CasOnHookMinMakeTime_Type(Integer32):
    """Custom type ds0CasOnHookMinMakeTime based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasOnHookMinMakeTime_Type.__name__ = "Integer32"
_Ds0CasOnHookMinMakeTime_Object = MibTableColumn
ds0CasOnHookMinMakeTime = _Ds0CasOnHookMinMakeTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 16),
    _Ds0CasOnHookMinMakeTime_Type()
)
ds0CasOnHookMinMakeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasOnHookMinMakeTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasOnHookMinMakeTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasOnHookMinMakeTime.setDescription("This indicates the the minimum time in msecs for which the on hook pattern should be present in order for it to be recognised else the signal will be considered to be a spurious signal and will be ignored. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint. This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..1000")


class _Ds0CasOffHookMinMakeTime_Type(Integer32):
    """Custom type ds0CasOffHookMinMakeTime based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasOffHookMinMakeTime_Type.__name__ = "Integer32"
_Ds0CasOffHookMinMakeTime_Object = MibTableColumn
ds0CasOffHookMinMakeTime = _Ds0CasOffHookMinMakeTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 17),
    _Ds0CasOffHookMinMakeTime_Type()
)
ds0CasOffHookMinMakeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasOffHookMinMakeTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasOffHookMinMakeTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasOffHookMinMakeTime.setDescription("This indicates the minimum time in msecs for which the off hook pattern should be present in order for it to be recognised else the signal will be considered to be a spurious signal and will be ignored. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..1000")


class _Ds0CasWinkMinMakeTime_Type(Integer32):
    """Custom type ds0CasWinkMinMakeTime based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasWinkMinMakeTime_Type.__name__ = "Integer32"
_Ds0CasWinkMinMakeTime_Object = MibTableColumn
ds0CasWinkMinMakeTime = _Ds0CasWinkMinMakeTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 18),
    _Ds0CasWinkMinMakeTime_Type()
)
ds0CasWinkMinMakeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasWinkMinMakeTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasWinkMinMakeTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasWinkMinMakeTime.setDescription("The wink consists of off-hook A-B bit pattern, followed by on-hook A-B bit pattern in timed sequence. This object indicates the minimum duration for which the off-hook part of wink signal should persist. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..1000.")


class _Ds0CasWinkMaxMakeTime_Type(Integer32):
    """Custom type ds0CasWinkMaxMakeTime based on Integer32"""
    defaultValue = 350

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasWinkMaxMakeTime_Type.__name__ = "Integer32"
_Ds0CasWinkMaxMakeTime_Object = MibTableColumn
ds0CasWinkMaxMakeTime = _Ds0CasWinkMaxMakeTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 19),
    _Ds0CasWinkMaxMakeTime_Type()
)
ds0CasWinkMaxMakeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasWinkMaxMakeTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasWinkMaxMakeTime.setUnits("millisesconds")
if mibBuilder.loadTexts:
    ds0CasWinkMaxMakeTime.setDescription("The wink consists of off-hook A-B bit pattern, followed by on-hook A-B bit pattern in timed sequence. This object indicates the maximum duration for which the off-hook part of the wink signal should persist, if it exceeds this time limit the signal will be considered to be spurious and will be ignored. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..3000. The value for this object should be greater than or equal to ds0CasWinkMinMakeTime")


class _Ds0CasWinkBreakTime_Type(Integer32):
    """Custom type ds0CasWinkBreakTime based on Integer32"""
    defaultValue = 70

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasWinkBreakTime_Type.__name__ = "Integer32"
_Ds0CasWinkBreakTime_Object = MibTableColumn
ds0CasWinkBreakTime = _Ds0CasWinkBreakTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 20),
    _Ds0CasWinkBreakTime_Type()
)
ds0CasWinkBreakTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasWinkBreakTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasWinkBreakTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasWinkBreakTime.setDescription("The wink consists of off-hook A-B bit pattern, followed by on-hook A-B bit pattern in timed sequence. This object indicates the minimum duration for which the on-hook part of wink signal should persist. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..1000.")


class _Ds0CasGlareTime_Type(Integer32):
    """Custom type ds0CasGlareTime based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasGlareTime_Type.__name__ = "Integer32"
_Ds0CasGlareTime_Object = MibTableColumn
ds0CasGlareTime = _Ds0CasGlareTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 21),
    _Ds0CasGlareTime_Type()
)
ds0CasGlareTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasGlareTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasGlareTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasGlareTime.setDescription("When the terminating gateway receives off Hook event from the Call Agent it starts the timer specified in this object to see if the terminating side is also trying to originate a call. If this is true, we have a 'glare' condition. The way glare is resolved is thru this user programmable timer, we will not honor any off hook events from the originating PBX during this time. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non CAS. For a CAS line this object can only be configured only after associating this ds0 with an endpoint This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..10000.")


class _Ds0CasGaurdTime_Type(Integer32):
    """Custom type ds0CasGaurdTime based on Integer32"""
    defaultValue = 800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasGaurdTime_Type.__name__ = "Integer32"
_Ds0CasGaurdTime_Object = MibTableColumn
ds0CasGaurdTime = _Ds0CasGaurdTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 22),
    _Ds0CasGaurdTime_Type()
)
ds0CasGaurdTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasGaurdTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasGaurdTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasGaurdTime.setDescription("The gaurd time is the duration between the end of one call and the start of next call. This object specifies what should be such a duration. All state changes from the PBX are ignored for this duration. After receiving DLCX, this timer will be started for a period as configured in this object, and will not honor any off-hook events before the expiration of this timer. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..1000.")


class _Ds0CasDelayImmedStart_Type(Integer32):
    """Custom type ds0CasDelayImmedStart based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Ds0CasDelayImmedStart_Type.__name__ = "Integer32"
_Ds0CasDelayImmedStart_Object = MibTableColumn
ds0CasDelayImmedStart = _Ds0CasDelayImmedStart_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 23),
    _Ds0CasDelayImmedStart_Type()
)
ds0CasDelayImmedStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasDelayImmedStart.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasDelayImmedStart.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasDelayImmedStart.setDescription("This timer indicates the time that VISM should wait before outpulsing digits to the PBX after sending an off hook event. This applies only to immediate start protocol. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non cas. For a cas line this object CAN only be configured only after associating this ds0 with an endpoint. This object will be applicable if ds0CasParameterSource has a value of mibValue (2). The allowed range for this object is 10..1000.")


class _Ds0SignalingType_Type(Integer32):
    """Custom type ds0SignalingType based on Integer32"""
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
        *(("cas", 1),
          ("ccs", 2),
          ("none", 3))
    )


_Ds0SignalingType_Type.__name__ = "Integer32"
_Ds0SignalingType_Object = MibTableColumn
ds0SignalingType = _Ds0SignalingType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 24),
    _Ds0SignalingType_Type()
)
ds0SignalingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0SignalingType.setStatus("current")
if mibBuilder.loadTexts:
    ds0SignalingType.setDescription("This attribute indicates the type of signaling on the line to which this ds0 belongs. CAS - Channel Associated Signaling CCS - Common Channel Signaling none - no signaling used. This object will be implicitly set to line signaling type every time it changes.")


class _Ds0CasMinDelayDialTime_Type(Integer32):
    """Custom type ds0CasMinDelayDialTime based on Integer32"""
    defaultValue = 100


_Ds0CasMinDelayDialTime_Type.__name__ = "Integer32"
_Ds0CasMinDelayDialTime_Object = MibTableColumn
ds0CasMinDelayDialTime = _Ds0CasMinDelayDialTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 25),
    _Ds0CasMinDelayDialTime_Type()
)
ds0CasMinDelayDialTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasMinDelayDialTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasMinDelayDialTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasMinDelayDialTime.setReference("1. Generic Requirements, GR-506-CORE, Issue 1, June 1996, Revision 1, November 1996, 2. LSSGR: Signaling for Analog Interfaces Section 11.2.3 is about 'Delay-Dial Operation' (in general) In particular, section 11.2.3.1 ([R11-21] is about these timing requirements.")
if mibBuilder.loadTexts:
    ds0CasMinDelayDialTime.setDescription("This is an object for an E & M signaling protocol like wink-start for this ds0. The difference is that the address-control signal is different from wink. The originating VISM, on receiving a seize (AB=11) from the PBX, responds by sending the delay-dial (AB=11) signal back to the PBX. When the originating VISM is ready to collect the digits, it sends a start-dial (AB=00) signal. This operation is symmetric. So the terminating VISM, on seizing a trunk, should receive AB=11 (as an ack that the trunk is operational). Subsequently, when it receives the start signal (AB=00) from the connected PBX, it should outpulse the digits. The rest of the operation is similiar to wink-start. The allowed range for this object is 100..1000 with units in milliseconds. In delay-dial operation, the outgoing interface (this interface), after sending a seize signal (AB = 11), waits for the delay-dial signal (AB = 11). The delay-dial signal, apart from acknowledging the seize signal, tells this interface that the connected equipment is not ready for the digits yet. This object specifies the time in milliseconds, after which incoming AB=11 will be interpreted by this interface as the delay-dial signal.")


class _Ds0CasMinStartDialTime_Type(Integer32):
    """Custom type ds0CasMinStartDialTime based on Integer32"""
    defaultValue = 70


_Ds0CasMinStartDialTime_Type.__name__ = "Integer32"
_Ds0CasMinStartDialTime_Object = MibTableColumn
ds0CasMinStartDialTime = _Ds0CasMinStartDialTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 26),
    _Ds0CasMinStartDialTime_Type()
)
ds0CasMinStartDialTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasMinStartDialTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasMinStartDialTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasMinStartDialTime.setReference("1. Generic Requirements, GR-506-CORE, Issue 1, June 1996, Revision 1, November 1996, 2. LSSGR: Signaling for Analog Interfaces Section 11.2.3 is about 'Delay-Dial Operation' (in general) In particular, section 11.2.3.1 ([R11-22] and [R11-23]) is about these timing requirements.")
if mibBuilder.loadTexts:
    ds0CasMinStartDialTime.setDescription("This is an object for an E & M signaling protocol like wink-start for this ds0. The difference is that the address-control signal is different from wink. The originating VISM, on receiving a seize (AB=11) from the PBX, responds by sending the delay-dial (AB=11) signal back to the PBX. When the originating VISM is ready to collect the digits, it sends a start-dial (AB=00) signal. This operation is symmetric. So the terminating VISM, on seizing a trunk, should receive AB=11 (as an ack that the trunk is operational). Subsequently, when it receives the start signal (AB=00) from the connected PBX, it should outpulse the digits. The rest of the operation is similiar to wink-start. The allowed range for this object is 70..1000. In delay-dial operation, the outgoing interface (this interface), after receiving a delay-dial signal (AB=11) from the connected equipment, waits for the start-dial signal (AB = 00) before sending the digits to the connected equipment. The start-dial signal tells this interface that the connected equipment is ready for the digits. This object specifies the time in milliseconds, after which incoming AB=00 will be interpreted by this interface as the start dial signal.")


class _Ds0CasFlashMinMakeTime_Type(Integer32):
    """Custom type ds0CasFlashMinMakeTime based on Integer32"""
    defaultValue = 300


_Ds0CasFlashMinMakeTime_Type.__name__ = "Integer32"
_Ds0CasFlashMinMakeTime_Object = MibTableColumn
ds0CasFlashMinMakeTime = _Ds0CasFlashMinMakeTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 27),
    _Ds0CasFlashMinMakeTime_Type()
)
ds0CasFlashMinMakeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasFlashMinMakeTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasFlashMinMakeTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasFlashMinMakeTime.setDescription("Flash is a CAS signal generated by users to request special services. The interpretation of the flash depends on the protocol in use. The signal itself is an on-hook followed by an off-hook. This object specifies the minimum duration for the signal to be recognized as a flash by VISM. This duration, expressed in milliseconds, is defined as the elapsed time between the off-to-on-hook transition followed by the on-to-off-hook transition. If the on-hook duration is shorter than the value of this object, the signal will be ignored. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non-CAS. For a CAS line, this object can only be configured after associating this ds0 with an endpoint. If no endpoint was added for this Ds0, any configuration attempt will be rejected. This object will be applicable if ds0CasParameterSource has a value of mibvalue (2). The allowed range for this object is 50..1550.")


class _Ds0CasFlashMaxMakeTime_Type(Integer32):
    """Custom type ds0CasFlashMaxMakeTime based on Integer32"""
    defaultValue = 1400


_Ds0CasFlashMaxMakeTime_Type.__name__ = "Integer32"
_Ds0CasFlashMaxMakeTime_Object = MibTableColumn
ds0CasFlashMaxMakeTime = _Ds0CasFlashMaxMakeTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 28),
    _Ds0CasFlashMaxMakeTime_Type()
)
ds0CasFlashMaxMakeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasFlashMaxMakeTime.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasFlashMaxMakeTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ds0CasFlashMaxMakeTime.setDescription("Flash is a CAS signal generated by users to request special services. The interpretation of the flash depends on the protocol in use. The signal itself is an on-hook followed by an off-hook. This object specifies the maximum duration for the signal to be recognized as a flash by VISM. This duration, expressed in milliseconds, is defined as the elapsed time between the off-to-on-hook transition followed by the on-to-off-hook transition. If the on-hook duration is longer than the value of this object, the signal will be ignored. This object cannot be configured if the signaling type for the line to which this ds0 belongs is non-CAS. For a CAS line, this object can only be configured after associating this ds0 with an endpoint. This means that if no endpoint was added for this Ds0, any configuration set attempt will be rejected, but any get will be allowed. This object will be applicable if ds0CasParameterSource has a value of 'mibvalue'(2). The allowed range for this object is 50..1550. The value of this object should be greater than or equal to ds0CasFlashMinMakeTime.")


class _Ds0CasDirectionality_Type(Integer32):
    """Custom type ds0CasDirectionality based on Integer32"""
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
        *(("bidirectional", 1),
          ("incoming", 2),
          ("outgoing", 3))
    )


_Ds0CasDirectionality_Type.__name__ = "Integer32"
_Ds0CasDirectionality_Object = MibTableColumn
ds0CasDirectionality = _Ds0CasDirectionality_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 29),
    _Ds0CasDirectionality_Type()
)
ds0CasDirectionality.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasDirectionality.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasDirectionality.setDescription("This object specifies the direction in which CAS calls will be accepted on this endpoint. If this object is set to bidirectional(1): VISM can send and receive calls on this endpoint incoming(2) : calls from the connected PBX will be accepted by VISM on this endpoint. outgoing(3) : VISM will send calls towards the connected PBX and not accept calls from the PBX. The main difference between bidirectional and one-way trunks is the occurrence of glare. On bidirectional trunks, since both VISM and the connected PBX can seize the endpoint at approximately the same time, glare (dual seizure) is likely to occur. The protocol assigned to a bidirectional endpoint should be capable of detecting and resolving glare. Wink-start and delay-dial are examples of protocols capable of glare handling and immediate-start, ground-start and loop-start, of those that cannot. This object cannot be configured if the signaling type for the DS1 line to which this ds0 belongs is non-CAS. For a CAS line, this object can only be configured after associating this ds0 with an endpoint. This means that if no endpoint was added for this Ds0, any configuration set attempt will be rejected, but any get will be allowed.")


class _Ds0CasGlarePolicy_Type(Integer32):
    """Custom type ds0CasGlarePolicy based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("controlling", 1),
          ("releasing", 2))
    )


_Ds0CasGlarePolicy_Type.__name__ = "Integer32"
_Ds0CasGlarePolicy_Object = MibTableColumn
ds0CasGlarePolicy = _Ds0CasGlarePolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 30),
    _Ds0CasGlarePolicy_Type()
)
ds0CasGlarePolicy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasGlarePolicy.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasGlarePolicy.setDescription("This object specifies how a bidirectional endpoint should resolve glare. This object will be used only if dsx0VismDirectionality of the endpoint is 'bidirectional'. When glare is detected, if this object is set to controlling, VISM will wait for the connected PBX to assert on-hook. When the connected PBX goes on-hook, VISM proceeds to dial the numbers out waits for answer. If this object is set to releasing(2), VISM indicates the glare situation to the Call Agent (as specified by the control protocol), prepares to collect digits from the PBX and asserts on hook. The incoming call should go through. If the CAS protocol assigned to the endpoint cannot detect glare or if it cannot resolve glare according to the policy provisioned via this object, this object will not be used. This object cannot be configured if the signaling type for the DS1 line to which this ds0 belongs is non-CAS. For a CAS line, this object can only be configured after associating this ds0 with an endpoint. This means that if no endpoint was added for this Ds0, any configuration set attempt will be rejected, but any get will be allowed.")


class _Ds0CasIncomingMgcpPackage_Type(DisplayString):
    """Custom type ds0CasIncomingMgcpPackage based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_Ds0CasIncomingMgcpPackage_Type.__name__ = "DisplayString"
_Ds0CasIncomingMgcpPackage_Object = MibTableColumn
ds0CasIncomingMgcpPackage = _Ds0CasIncomingMgcpPackage_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 31),
    _Ds0CasIncomingMgcpPackage_Type()
)
ds0CasIncomingMgcpPackage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasIncomingMgcpPackage.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasIncomingMgcpPackage.setDescription("This object, in conjunction with the card level persistentXgcpEventsTable, controls how persistent CAS events (like seize, disconnect, etc) related to an incoming call observed on this DS0 are notified to the Media Gateway Controller (MGC). At the card level, the persistentXgcpEventsTable allows MGCP package-event combinations to be configured as persistent. For example, when L/hd is added to the persistentXgcpEventsTable, the hook-down event in line package will be notified to the MGC every time it is observed without the MGC requesting for that event. Since the same CAS event can map to different MGCP events under different packages (eg. the CAS event 'seize' can be 'sup' in 'MS' package and 'hd' in 'BL' package) and different lines could be running different packages at a given time, there needs to be a per-DS0 object indicating what package should be used while notifying CAS events observed on that DS0. This object, ds0CasIncomingMgcpPackage specifies the package that will be used while notifying CAS events observed on an incoming call on this DS0. This object can be set to a package name from xgcpCapabilityPackageTable whose xgcpCapabilityPackageEnable is true or the string 'basic' indicating that one of the basic packages in that table (G, T, L, H, R, D or M) to which the observed event belongs can be used. This object is used only if the protocol is MGCP. If the notification is in response to an RQNT, VISM uses the package (and event name) that the MGC used to request the event regardless what this object is set to. In the absence of an RQNT, the observed CAS event is encoded according to the package that this object specifies. A 'seize' observed on the CAS signaling channel on this DS0, for example is encoded as 'ms/sup' if this object is set to 'ms', 'bl/hd' if this object is set to 'bl' or as 'L/hd' if this object is set to 'basic'. If this package/event is present in persistentXgcpEventsTable, a notification is generated, otherwise this event is discarded. An attempt to set this object to a package name whose xgcpCapabilityPackageEnable is false in xgcpCapabilityPackageTable will fail. This object is used only if the ds0CasDirectionality is set to 'bidirectional' or 'incoming'.")


class _Ds0CasOutgoingMgcpPackage_Type(DisplayString):
    """Custom type ds0CasOutgoingMgcpPackage based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_Ds0CasOutgoingMgcpPackage_Type.__name__ = "DisplayString"
_Ds0CasOutgoingMgcpPackage_Object = MibTableColumn
ds0CasOutgoingMgcpPackage = _Ds0CasOutgoingMgcpPackage_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 32),
    _Ds0CasOutgoingMgcpPackage_Type()
)
ds0CasOutgoingMgcpPackage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0CasOutgoingMgcpPackage.setStatus("current")
if mibBuilder.loadTexts:
    ds0CasOutgoingMgcpPackage.setDescription("This object, in conjunction with the card level persistentXgcpEventsTable, controls how persistent CAS events (like answer, disconnect, etc) related to an outgoing call observed on this DS0 are notified to the Media Gateway Controller (MGC). At the card level, the persistentXgcpEventsTable allows MGCP package-event combinations to be configured as persistent. For example, when L/hd is added to the persistentXgcpEventsTable, the hook-down event in line package will be notified to the MGC every time it is observed without the MGC requesting for that event. Since the same CAS event can map to different MGCP events under different packages (eg. the CAS event 'answer' can be 'ans' in 'MS' package and 'hd' in 'BL' package) and different lines could be running different packages at a given time, there needs to be a per-DS0 object indicating what package should be used while notifying CAS events observed on that DS0. This object, ds0CasOutgoingMgcpPackage specifies the package that will be used while notifying CAS events observed on an outgoing call on this DS0. This object can be set to a package name from xgcpCapabilityPackageTable whose xgcpCapabilityPackageEnable is true or the string 'basic' indicating that one of the basic packages in that table (G, T, L, H, R, D or M) to which the observed event belongs can be used. This object is used only if the protocol is MGCP. If the notification is in response to an RQNT, VISM uses the package (and event name) that the MGC used to request the event regardless what this object is set to. In the absence of an RQNT, the observed CAS event is encoded according to the package that this object specifies. An answer observed on the CAS signaling channel on this DS0, for example is encoded as 'ms/ans' if this object is set to 'ms', 'bl/hd' if this object is set to 'bl' or as 'L/hd' if this object is set to 'basic'. If this package/event is present in persistentXgcpEventsTable, a notification is generated, otherwise this event is discarded. An attempt to set this object to a package name whose xgcpCapabilityPackageEnable is false in xgcpCapabilityPackageTable will fail. This object is used only if the ds0CasDirectionality is set to 'bidirectional' or 'outgoing'.")


class _Ds0InputGain_Type(Integer32):
    """Custom type ds0InputGain based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-6, 14),
    )


_Ds0InputGain_Type.__name__ = "Integer32"
_Ds0InputGain_Object = MibTableColumn
ds0InputGain = _Ds0InputGain_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 33),
    _Ds0InputGain_Type()
)
ds0InputGain.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0InputGain.setStatus("current")
if mibBuilder.loadTexts:
    ds0InputGain.setUnits("dB - decibel")
if mibBuilder.loadTexts:
    ds0InputGain.setDescription("This object indicates the amount of gain inserted at the receiver side of a ds0 channel, in dB (decibel) units. The default value of this object is 0 dB. The input gain settings only define a gain/loss relative to the 0 dB setting. The absolute loss at the 0 dB setting could be implementation dependent based on the desired network loss plan. This object can be set when there are active call going on, and in this case the new gain will take effective immediately. It can also be set at both unbound endpoints and bound but non-active endpoints.")


class _Ds0OutputAttenuation_Type(Integer32):
    """Custom type ds0OutputAttenuation based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 14),
    )


_Ds0OutputAttenuation_Type.__name__ = "Integer32"
_Ds0OutputAttenuation_Object = MibTableColumn
ds0OutputAttenuation = _Ds0OutputAttenuation_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 34),
    _Ds0OutputAttenuation_Type()
)
ds0OutputAttenuation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0OutputAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    ds0OutputAttenuation.setUnits("dB - decibel")
if mibBuilder.loadTexts:
    ds0OutputAttenuation.setDescription("This object contains the amount of attenuation inserted at the transmit side of a ds0 channel, in dB (decibel) units. The output attenuation settings only define a loss relative to 0 dB setting. The absolute loss at the 0 dB setting could be implementation dependent based on the desired network loss plan. This object can be set when there are active call going on, and in this case the new gain will take effective immediately. It can also be set at both unbound endpoints and bound but non-active endpoints. ")


class _Ds0MusicThreshold_Type(Integer32):
    """Custom type ds0MusicThreshold based on Integer32"""
    defaultValue = -38

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-70, -30),
    )


_Ds0MusicThreshold_Type.__name__ = "Integer32"
_Ds0MusicThreshold_Object = MibTableColumn
ds0MusicThreshold = _Ds0MusicThreshold_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 35),
    _Ds0MusicThreshold_Type()
)
ds0MusicThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0MusicThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ds0MusicThreshold.setDescription("The indicates Music On Hold Threshold in dBm. Based on this value, VISM DSP will interprete the incoming signal from TDM side as either silence or voice, and consequently turn on or off VAD. This object can be set when there is active call going on at the ds0 channel, and at both unbound endpoints and bound non-active endpoints. ")


class _Ds0SidPacket_Type(TruthValue):
    """Custom type ds0SidPacket based on TruthValue"""
    defaultValue = 1


_Ds0SidPacket_Type.__name__ = "TruthValue"
_Ds0SidPacket_Object = MibTableColumn
ds0SidPacket = _Ds0SidPacket_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 36),
    _Ds0SidPacket_Type()
)
ds0SidPacket.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0SidPacket.setStatus("current")
if mibBuilder.loadTexts:
    ds0SidPacket.setDescription("This object specifies whether the Silence Indication Detection (SID) packet should be generated when silence suppression is in active mode. The SID packet indicates the noise level during silence, which is used as a reference to generate comfort noise on the other side of the gateway. This object is used for VoIP only.")


class _Ds0ExecDiag_Type(TruthValue):
    """Custom type ds0ExecDiag based on TruthValue"""
    defaultValue = 1


_Ds0ExecDiag_Type.__name__ = "TruthValue"
_Ds0ExecDiag_Object = MibTableColumn
ds0ExecDiag = _Ds0ExecDiag_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 37),
    _Ds0ExecDiag_Type()
)
ds0ExecDiag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0ExecDiag.setStatus("current")
if mibBuilder.loadTexts:
    ds0ExecDiag.setDescription("This object indicates the status of DSP channel level RAS on the VISM. When it is enable VISM will configure the DSP through HOST-DSP message on the individual channel.")


class _Ds0Companding_Type(Integer32):
    """Custom type ds0Companding based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("uLaw", 1),
          ("aLaw", 2))
    )


_Ds0Companding_Type.__name__ = "Integer32"
_Ds0Companding_Object = MibTableColumn
ds0Companding = _Ds0Companding_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 38),
    _Ds0Companding_Type()
)
ds0Companding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0Companding.setStatus("current")
if mibBuilder.loadTexts:
    ds0Companding.setDescription("This object indicates whether input from / output to the TDM side of DS0 is u-law or a-law stream. The setting of this object will not take effect unless the corresponding DSP channel is closed and re-opened.")
_Ds0RxCasTransTblName_Type = DisplayString
_Ds0RxCasTransTblName_Object = MibTableColumn
ds0RxCasTransTblName = _Ds0RxCasTransTblName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 39),
    _Ds0RxCasTransTblName_Type()
)
ds0RxCasTransTblName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0RxCasTransTblName.setStatus("current")
if mibBuilder.loadTexts:
    ds0RxCasTransTblName.setDescription("This object identifies the template name 'cvcmCasTemplateName' in the CISCO-VOICE-CAS-MODULE-MIB associated with the receive signaling channel on a DS0.")
_Ds0TxCasTransTblName_Type = DisplayString
_Ds0TxCasTransTblName_Object = MibTableColumn
ds0TxCasTransTblName = _Ds0TxCasTransTblName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 40),
    _Ds0TxCasTransTblName_Type()
)
ds0TxCasTransTblName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0TxCasTransTblName.setStatus("current")
if mibBuilder.loadTexts:
    ds0TxCasTransTblName.setDescription("This object identifies the template name 'cvcmCasTemplateName' in the CISCO-VOICE-CAS-MODULE-MIB associated with the transmit signaling channel on a DS0.")


class _Ds0TxRxCasConfig_Type(Integer32):
    """Custom type ds0TxRxCasConfig based on Integer32"""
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
        *(("transmit", 1),
          ("receive", 2),
          ("bidirectional", 3),
          ("none", 4))
    )


_Ds0TxRxCasConfig_Type.__name__ = "Integer32"
_Ds0TxRxCasConfig_Object = MibTableColumn
ds0TxRxCasConfig = _Ds0TxRxCasConfig_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 1, 1, 41),
    _Ds0TxRxCasConfig_Type()
)
ds0TxRxCasConfig.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0TxRxCasConfig.setStatus("current")
if mibBuilder.loadTexts:
    ds0TxRxCasConfig.setDescription("This object indicates configuration on a DS0. 'transmit'- Configure transmit signaling channel on the DSP with user defined CAS pattern to translate incoming ABCD CAS bits from the TDM 'receive'- Configure receive signaling channel on the DSP with user defined CAS pattern to translate the outgoing ABCD CAS bits on the TDM 'bidirectional'- Configure transmit and receive signaling channel on the DSP with user defined CAS pattern to translate incoming and outgoing ABCD CAS bits on the TDM 'none'- Signaling channel is using default ABCD CAS pattern specified by the DSP.")
_Dsx0VismChanMapTable_Object = MibTable
dsx0VismChanMapTable = _Dsx0VismChanMapTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 2)
)
if mibBuilder.loadTexts:
    dsx0VismChanMapTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx0VismChanMapTable.setDescription("This table is created implicitly at the time of creating and deleting the endpoints. This table provides the mapping information from a line and channel to obtain an index for that channel.")
_Dsx0VismChanMapEntry_Object = MibTableRow
dsx0VismChanMapEntry = _Dsx0VismChanMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 2, 1)
)
dsx0VismChanMapEntry.setIndexNames(
    (0, "CISCO-VISM-DSX0-MIB", "dsx1LineNum"),
    (0, "CISCO-VISM-DSX0-MIB", "ds0ChanNum"),
)
if mibBuilder.loadTexts:
    dsx0VismChanMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx0VismChanMapEntry.setDescription("Each entry represents the mapping from dsx1Line number to ds0 channel Number and provides the ifIndex mapping.")


class _Dsx1LineNum_Type(Integer32):
    """Custom type dsx1LineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_Dsx1LineNum_Type.__name__ = "Integer32"
_Dsx1LineNum_Object = MibTableColumn
dsx1LineNum = _Dsx1LineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 2, 1, 1),
    _Dsx1LineNum_Type()
)
dsx1LineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx1LineNum.setStatus("current")
if mibBuilder.loadTexts:
    dsx1LineNum.setDescription("This object describes the physical line number on VISM card.")


class _Ds0ChanNum_Type(Integer32):
    """Custom type ds0ChanNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_Ds0ChanNum_Type.__name__ = "Integer32"
_Ds0ChanNum_Object = MibTableColumn
ds0ChanNum = _Ds0ChanNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 2, 1, 2),
    _Ds0ChanNum_Type()
)
ds0ChanNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0ChanNum.setStatus("current")
if mibBuilder.loadTexts:
    ds0ChanNum.setDescription("This object describes the ds0 number or channel number within a T1 or E1 line. The valid channel numbers are 1 to 24 for T1 line and 1 - 31 for E1 line.")


class _Ds0ChanMapIfIndex_Type(Integer32):
    """Custom type ds0ChanMapIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Ds0ChanMapIfIndex_Type.__name__ = "Integer32"
_Ds0ChanMapIfIndex_Object = MibTableColumn
ds0ChanMapIfIndex = _Ds0ChanMapIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 2, 1, 3),
    _Ds0ChanMapIfIndex_Type()
)
ds0ChanMapIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0ChanMapIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ds0ChanMapIfIndex.setDescription("This object describes the ifIndex derived based on the line number and the channel number within the line according to the formula: IfIndex = 31 * (Ds1# - 1) + ds0# where : Ds1# - The T1/E1 line number in the range 1 - 8. ds0# - The ds0 channel number ranging from 1 to 24 for T1 and 1 to 31 for E1.")
_VismDs0LineStatsTable_Object = MibTable
vismDs0LineStatsTable = _VismDs0LineStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3)
)
if mibBuilder.loadTexts:
    vismDs0LineStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    vismDs0LineStatsTable.setDescription("This table contains information on DS0s configured on DS1 interface.")
_VismDs0LineStatsEntry_Object = MibTableRow
vismDs0LineStatsEntry = _VismDs0LineStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1)
)
vismDs0LineStatsEntry.setIndexNames(
    (0, "CISCO-VISM-DSX0-MIB", "ds0LineNum"),
)
if mibBuilder.loadTexts:
    vismDs0LineStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismDs0LineStatsEntry.setDescription("An entry in the vismDs0LineStatsTable. Each entry contains following information applicable for each DS1 interface: Total DS0s Free DS0s Active DS0s Blocked DS0s.")


class _Ds0LineNum_Type(Integer32):
    """Custom type ds0LineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_Ds0LineNum_Type.__name__ = "Integer32"
_Ds0LineNum_Object = MibTableColumn
ds0LineNum = _Ds0LineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 1),
    _Ds0LineNum_Type()
)
ds0LineNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0LineNum.setStatus("current")
if mibBuilder.loadTexts:
    ds0LineNum.setDescription("This object is the identifier of a DS1/E1 Interface on a managed device. The number of entries is 8 in a VISM and VISM-PR card.")


class _LineTotalDs0Count_Type(Integer32):
    """Custom type lineTotalDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_LineTotalDs0Count_Type.__name__ = "Integer32"
_LineTotalDs0Count_Object = MibTableColumn
lineTotalDs0Count = _LineTotalDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 2),
    _LineTotalDs0Count_Type()
)
lineTotalDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineTotalDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    lineTotalDs0Count.setDescription("This is the total number of ds0s configured on this DS1 line.")


class _LineFreeDs0Count_Type(Integer32):
    """Custom type lineFreeDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_LineFreeDs0Count_Type.__name__ = "Integer32"
_LineFreeDs0Count_Object = MibTableColumn
lineFreeDs0Count = _LineFreeDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 3),
    _LineFreeDs0Count_Type()
)
lineFreeDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineFreeDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    lineFreeDs0Count.setDescription("This is the total number of free ds0s on this DS1 line.")


class _LineActiveDs0Count_Type(Integer32):
    """Custom type lineActiveDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_LineActiveDs0Count_Type.__name__ = "Integer32"
_LineActiveDs0Count_Object = MibTableColumn
lineActiveDs0Count = _LineActiveDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 4),
    _LineActiveDs0Count_Type()
)
lineActiveDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineActiveDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    lineActiveDs0Count.setDescription("This is the number of active ds0s on this line.")


class _LineBlockDs0Count_Type(Integer32):
    """Custom type lineBlockDs0Count based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_LineBlockDs0Count_Type.__name__ = "Integer32"
_LineBlockDs0Count_Object = MibTableColumn
lineBlockDs0Count = _LineBlockDs0Count_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 5),
    _LineBlockDs0Count_Type()
)
lineBlockDs0Count.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineBlockDs0Count.setStatus("current")
if mibBuilder.loadTexts:
    lineBlockDs0Count.setDescription("This is the number of blocked ds0s on this line.")


class _LineActiveHighWaterMark_Type(Integer32):
    """Custom type lineActiveHighWaterMark based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 31),
    )


_LineActiveHighWaterMark_Type.__name__ = "Integer32"
_LineActiveHighWaterMark_Object = MibTableColumn
lineActiveHighWaterMark = _LineActiveHighWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 6),
    _LineActiveHighWaterMark_Type()
)
lineActiveHighWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lineActiveHighWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    lineActiveHighWaterMark.setDescription("This is the high water mark number of ds0s that were active simultaneously on the line.")


class _LineStatsClrButton_Type(Integer32):
    """Custom type lineStatsClrButton based on Integer32"""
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


_LineStatsClrButton_Type.__name__ = "Integer32"
_LineStatsClrButton_Object = MibTableColumn
lineStatsClrButton = _LineStatsClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 3, 1, 7),
    _LineStatsClrButton_Type()
)
lineStatsClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lineStatsClrButton.setStatus("current")
if mibBuilder.loadTexts:
    lineStatsClrButton.setDescription("This variable is used to clear the vism Ds0 line status entry. 1 = No action, 2 = Clear alarm.")
_VismDs0StatusTable_Object = MibTable
vismDs0StatusTable = _VismDs0StatusTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 4)
)
if mibBuilder.loadTexts:
    vismDs0StatusTable.setStatus("current")
if mibBuilder.loadTexts:
    vismDs0StatusTable.setDescription("This table contains ds0 status information on a DS1 interface.")
_VismDs0StatusEntry_Object = MibTableRow
vismDs0StatusEntry = _VismDs0StatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 4, 1)
)
vismDs0StatusEntry.setIndexNames(
    (0, "CISCO-VISM-DSX0-MIB", "ds0LineNumber"),
    (0, "CISCO-VISM-DSX0-MIB", "ds0Number"),
)
if mibBuilder.loadTexts:
    vismDs0StatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismDs0StatusEntry.setDescription("An entry in the Ds0 Status Table.")


class _Ds0LineNumber_Type(Integer32):
    """Custom type ds0LineNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_Ds0LineNumber_Type.__name__ = "Integer32"
_Ds0LineNumber_Object = MibTableColumn
ds0LineNumber = _Ds0LineNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 4, 1, 1),
    _Ds0LineNumber_Type()
)
ds0LineNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0LineNumber.setStatus("current")
if mibBuilder.loadTexts:
    ds0LineNumber.setDescription("This object is the identifier of a DS1/E1 Interface on a managed device. The number of entries is 8 in a VISM and VISM-PR card.")


class _Ds0Number_Type(Integer32):
    """Custom type ds0Number based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 31),
    )


_Ds0Number_Type.__name__ = "Integer32"
_Ds0Number_Object = MibTableColumn
ds0Number = _Ds0Number_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 4, 1, 2),
    _Ds0Number_Type()
)
ds0Number.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0Number.setStatus("current")
if mibBuilder.loadTexts:
    ds0Number.setDescription("This object identifies the ds0 number on a DS1 interface.")


class _Ds0Status_Type(Integer32):
    """Custom type ds0Status based on Integer32"""
    defaultValue = 5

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
        *(("idle", 1),
          ("busy", 2),
          ("fault", 3),
          ("block", 4),
          ("unknown", 5))
    )


_Ds0Status_Type.__name__ = "Integer32"
_Ds0Status_Object = MibTableColumn
ds0Status = _Ds0Status_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 4, 1, 3),
    _Ds0Status_Type()
)
ds0Status.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ds0Status.setStatus("current")
if mibBuilder.loadTexts:
    ds0Status.setDescription("This object is the status of the ds0. idle - This ds0 is in idle state. busy - This ds0 is in busy state. Ds0 enters this state when it is in the process of being setup for a call. fault - This ds0 is in fault(alarm) state. block - This ds0 is in block state. Ds0 can enter this state when the line or gateway is commissioned out of service.")


class _Ds0StatusClrButton_Type(Integer32):
    """Custom type ds0StatusClrButton based on Integer32"""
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


_Ds0StatusClrButton_Type.__name__ = "Integer32"
_Ds0StatusClrButton_Object = MibTableColumn
ds0StatusClrButton = _Ds0StatusClrButton_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 7, 4, 1, 4),
    _Ds0StatusClrButton_Type()
)
ds0StatusClrButton.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ds0StatusClrButton.setStatus("current")
if mibBuilder.loadTexts:
    ds0StatusClrButton.setDescription("This variable is used to clear the vism Ds0 status. 1 = No action, 2 = Clear alarm")
_CiscoVismDsx0MIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismDsx0MIBConformance = _CiscoVismDsx0MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2)
)
_CiscoVismDsx0MIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismDsx0MIBGroups = _CiscoVismDsx0MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1)
)
_CiscoVismDsx0MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismDsx0MIBCompliances = _CiscoVismDsx0MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 2)
)

# Managed Objects groups

ciscoVismCardStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 1)
)
ciscoVismCardStatsGroup.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "vismTotalDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "vismFreeDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "vismActiveDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "vismBlockDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "vismActiveHighWaterMark"),
        ("CISCO-VISM-DSX0-MIB", "vismDs0CardStatsClrButton"))
)
if mibBuilder.loadTexts:
    ciscoVismCardStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismCardStatsGroup.setDescription("The collection of objects used for DS0 Statistics applicable to VISM Module.")

ciscoVismDsx0LineStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 2)
)
ciscoVismDsx0LineStatsGroup.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "ds0LineNum"),
        ("CISCO-VISM-DSX0-MIB", "lineTotalDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "lineFreeDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "lineActiveDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "lineBlockDs0Count"),
        ("CISCO-VISM-DSX0-MIB", "lineActiveHighWaterMark"),
        ("CISCO-VISM-DSX0-MIB", "lineStatsClrButton"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0LineStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismDsx0LineStatsGroup.setDescription("The collection of objects used for DS0 Line statistics.")

ciscoVismDsx0StatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 3)
)
ciscoVismDsx0StatusGroup.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "ds0LineNumber"),
        ("CISCO-VISM-DSX0-MIB", "ds0Number"),
        ("CISCO-VISM-DSX0-MIB", "ds0Status"),
        ("CISCO-VISM-DSX0-MIB", "ds0StatusClrButton"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0StatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismDsx0StatusGroup.setDescription("The collection of objects used for DS0 status.")

ciscoVismDsx0ConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 4)
)
ciscoVismDsx0ConfGroup.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "ds0IfIndex"),
        ("CISCO-VISM-DSX0-MIB", "ds0RobbedBitSignalling"),
        ("CISCO-VISM-DSX0-MIB", "ds0IdleCode"),
        ("CISCO-VISM-DSX0-MIB", "ds0SeizedCode"),
        ("CISCO-VISM-DSX0-MIB", "ds0ReceivedCode"),
        ("CISCO-VISM-DSX0-MIB", "ds0BundleMapped"),
        ("CISCO-VISM-DSX0-MIB", "ds0IfType"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasVariantName"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasCadenceOnTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasCadenceOffTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0InsertLocalCas"),
        ("CISCO-VISM-DSX0-MIB", "ds0LocalCasPattern"),
        ("CISCO-VISM-DSX0-MIB", "ds0LoopbackCommand"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasParameterSource"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasOnHookMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasOffHookMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasWinkMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasWinkMaxMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasWinkBreakTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasGlareTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasGaurdTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasDelayImmedStart"),
        ("CISCO-VISM-DSX0-MIB", "ds0SignalingType"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasMinDelayDialTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasMinStartDialTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasFlashMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasFlashMaxMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasDirectionality"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasGlarePolicy"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasIncomingMgcpPackage"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasOutgoingMgcpPackage"),
        ("CISCO-VISM-DSX0-MIB", "ds0InputGain"),
        ("CISCO-VISM-DSX0-MIB", "ds0OutputAttenuation"),
        ("CISCO-VISM-DSX0-MIB", "ds0MusicThreshold"),
        ("CISCO-VISM-DSX0-MIB", "ds0SidPacket"),
        ("CISCO-VISM-DSX0-MIB", "ds0ExecDiag"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0ConfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVismDsx0ConfGroup.setDescription("The collection of objects used for DS0 configuration in VISM module.")

ciscoVismDsx0ChanMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 5)
)
ciscoVismDsx0ChanMapGroup.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "dsx1LineNum"),
        ("CISCO-VISM-DSX0-MIB", "ds0ChanNum"),
        ("CISCO-VISM-DSX0-MIB", "ds0ChanMapIfIndex"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0ChanMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismDsx0ChanMapGroup.setDescription("The collection of objects used for mapping DS0 to ifIndex.")

ciscoVismDsx0ConfDeprecatedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 6)
)
ciscoVismDsx0ConfDeprecatedGroup.setObjects(
    ("CISCO-VISM-DSX0-MIB", "ds0TransmitCodesEnable")
)
if mibBuilder.loadTexts:
    ciscoVismDsx0ConfDeprecatedGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoVismDsx0ConfDeprecatedGroup.setDescription("The collection of objects that were supported earlier but deprecated now.")

ciscoVismDsx0ConfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 1, 7)
)
ciscoVismDsx0ConfGroup2.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "ds0IfIndex"),
        ("CISCO-VISM-DSX0-MIB", "ds0RobbedBitSignalling"),
        ("CISCO-VISM-DSX0-MIB", "ds0IdleCode"),
        ("CISCO-VISM-DSX0-MIB", "ds0SeizedCode"),
        ("CISCO-VISM-DSX0-MIB", "ds0ReceivedCode"),
        ("CISCO-VISM-DSX0-MIB", "ds0BundleMapped"),
        ("CISCO-VISM-DSX0-MIB", "ds0IfType"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasVariantName"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasCadenceOnTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasCadenceOffTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0InsertLocalCas"),
        ("CISCO-VISM-DSX0-MIB", "ds0LocalCasPattern"),
        ("CISCO-VISM-DSX0-MIB", "ds0LoopbackCommand"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasParameterSource"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasOnHookMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasOffHookMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasWinkMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasWinkMaxMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasWinkBreakTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasGlareTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasGaurdTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasDelayImmedStart"),
        ("CISCO-VISM-DSX0-MIB", "ds0SignalingType"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasMinDelayDialTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasMinStartDialTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasFlashMinMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasFlashMaxMakeTime"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasDirectionality"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasGlarePolicy"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasIncomingMgcpPackage"),
        ("CISCO-VISM-DSX0-MIB", "ds0CasOutgoingMgcpPackage"),
        ("CISCO-VISM-DSX0-MIB", "ds0InputGain"),
        ("CISCO-VISM-DSX0-MIB", "ds0OutputAttenuation"),
        ("CISCO-VISM-DSX0-MIB", "ds0MusicThreshold"),
        ("CISCO-VISM-DSX0-MIB", "ds0SidPacket"),
        ("CISCO-VISM-DSX0-MIB", "ds0ExecDiag"),
        ("CISCO-VISM-DSX0-MIB", "ds0Companding"),
        ("CISCO-VISM-DSX0-MIB", "ds0RxCasTransTblName"),
        ("CISCO-VISM-DSX0-MIB", "ds0TxCasTransTblName"),
        ("CISCO-VISM-DSX0-MIB", "ds0TxRxCasConfig"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0ConfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismDsx0ConfGroup2.setDescription("The collection of objects used for DS0 configuration in VISM module.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismDsx0Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 2, 1)
)
ciscoVismDsx0Compliance.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0LineStatsGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0StatusGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0ConfGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0ChanMapGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismCardStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0Compliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVismDsx0Compliance.setDescription("The compliance statement for objects related to DS0 mib objects.")

ciscoVismDsx0Compliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 81, 2, 2, 2)
)
ciscoVismDsx0Compliance2.setObjects(
      *(("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0LineStatsGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0StatusGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0ConfGroup2"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismDsx0ChanMapGroup"),
        ("CISCO-VISM-DSX0-MIB", "ciscoVismCardStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoVismDsx0Compliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismDsx0Compliance2.setDescription("The compliance statement for objects related to DS0 mib objects.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-DSX0-MIB",
    **{"vismDs0CardStats": vismDs0CardStats,
       "vismTotalDs0Count": vismTotalDs0Count,
       "vismFreeDs0Count": vismFreeDs0Count,
       "vismActiveDs0Count": vismActiveDs0Count,
       "vismBlockDs0Count": vismBlockDs0Count,
       "vismActiveHighWaterMark": vismActiveHighWaterMark,
       "vismDs0CardStatsClrButton": vismDs0CardStatsClrButton,
       "dsx0VismCnfTable": dsx0VismCnfTable,
       "dsx0VismCnfEntry": dsx0VismCnfEntry,
       "ds0IfIndex": ds0IfIndex,
       "ds0RobbedBitSignalling": ds0RobbedBitSignalling,
       "ds0IdleCode": ds0IdleCode,
       "ds0SeizedCode": ds0SeizedCode,
       "ds0ReceivedCode": ds0ReceivedCode,
       "ds0TransmitCodesEnable": ds0TransmitCodesEnable,
       "ds0BundleMapped": ds0BundleMapped,
       "ds0IfType": ds0IfType,
       "ds0CasVariantName": ds0CasVariantName,
       "ds0CasCadenceOnTime": ds0CasCadenceOnTime,
       "ds0CasCadenceOffTime": ds0CasCadenceOffTime,
       "ds0InsertLocalCas": ds0InsertLocalCas,
       "ds0LocalCasPattern": ds0LocalCasPattern,
       "ds0LoopbackCommand": ds0LoopbackCommand,
       "ds0CasParameterSource": ds0CasParameterSource,
       "ds0CasOnHookMinMakeTime": ds0CasOnHookMinMakeTime,
       "ds0CasOffHookMinMakeTime": ds0CasOffHookMinMakeTime,
       "ds0CasWinkMinMakeTime": ds0CasWinkMinMakeTime,
       "ds0CasWinkMaxMakeTime": ds0CasWinkMaxMakeTime,
       "ds0CasWinkBreakTime": ds0CasWinkBreakTime,
       "ds0CasGlareTime": ds0CasGlareTime,
       "ds0CasGaurdTime": ds0CasGaurdTime,
       "ds0CasDelayImmedStart": ds0CasDelayImmedStart,
       "ds0SignalingType": ds0SignalingType,
       "ds0CasMinDelayDialTime": ds0CasMinDelayDialTime,
       "ds0CasMinStartDialTime": ds0CasMinStartDialTime,
       "ds0CasFlashMinMakeTime": ds0CasFlashMinMakeTime,
       "ds0CasFlashMaxMakeTime": ds0CasFlashMaxMakeTime,
       "ds0CasDirectionality": ds0CasDirectionality,
       "ds0CasGlarePolicy": ds0CasGlarePolicy,
       "ds0CasIncomingMgcpPackage": ds0CasIncomingMgcpPackage,
       "ds0CasOutgoingMgcpPackage": ds0CasOutgoingMgcpPackage,
       "ds0InputGain": ds0InputGain,
       "ds0OutputAttenuation": ds0OutputAttenuation,
       "ds0MusicThreshold": ds0MusicThreshold,
       "ds0SidPacket": ds0SidPacket,
       "ds0ExecDiag": ds0ExecDiag,
       "ds0Companding": ds0Companding,
       "ds0RxCasTransTblName": ds0RxCasTransTblName,
       "ds0TxCasTransTblName": ds0TxCasTransTblName,
       "ds0TxRxCasConfig": ds0TxRxCasConfig,
       "dsx0VismChanMapTable": dsx0VismChanMapTable,
       "dsx0VismChanMapEntry": dsx0VismChanMapEntry,
       "dsx1LineNum": dsx1LineNum,
       "ds0ChanNum": ds0ChanNum,
       "ds0ChanMapIfIndex": ds0ChanMapIfIndex,
       "vismDs0LineStatsTable": vismDs0LineStatsTable,
       "vismDs0LineStatsEntry": vismDs0LineStatsEntry,
       "ds0LineNum": ds0LineNum,
       "lineTotalDs0Count": lineTotalDs0Count,
       "lineFreeDs0Count": lineFreeDs0Count,
       "lineActiveDs0Count": lineActiveDs0Count,
       "lineBlockDs0Count": lineBlockDs0Count,
       "lineActiveHighWaterMark": lineActiveHighWaterMark,
       "lineStatsClrButton": lineStatsClrButton,
       "vismDs0StatusTable": vismDs0StatusTable,
       "vismDs0StatusEntry": vismDs0StatusEntry,
       "ds0LineNumber": ds0LineNumber,
       "ds0Number": ds0Number,
       "ds0Status": ds0Status,
       "ds0StatusClrButton": ds0StatusClrButton,
       "ciscoVismDsx0MIB": ciscoVismDsx0MIB,
       "ciscoVismDsx0MIBConformance": ciscoVismDsx0MIBConformance,
       "ciscoVismDsx0MIBGroups": ciscoVismDsx0MIBGroups,
       "ciscoVismCardStatsGroup": ciscoVismCardStatsGroup,
       "ciscoVismDsx0LineStatsGroup": ciscoVismDsx0LineStatsGroup,
       "ciscoVismDsx0StatusGroup": ciscoVismDsx0StatusGroup,
       "ciscoVismDsx0ConfGroup": ciscoVismDsx0ConfGroup,
       "ciscoVismDsx0ChanMapGroup": ciscoVismDsx0ChanMapGroup,
       "ciscoVismDsx0ConfDeprecatedGroup": ciscoVismDsx0ConfDeprecatedGroup,
       "ciscoVismDsx0ConfGroup2": ciscoVismDsx0ConfGroup2,
       "ciscoVismDsx0MIBCompliances": ciscoVismDsx0MIBCompliances,
       "ciscoVismDsx0Compliance": ciscoVismDsx0Compliance,
       "ciscoVismDsx0Compliance2": ciscoVismDsx0Compliance2}
)
